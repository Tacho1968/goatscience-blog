"""Reel del nº 9 (osteopontina): gancho en diálogo entre Tacho y la cabra (cartoon animado).

Uso: python3 make_reel9.py [frames]

Audios en audio9/ (WAV): g1 (voz de la cabra), bleat_short (balido) y t1…t6 (voz clonada
de Tacho, Voicebox/Qwen3-TTS con seseo). Si falta alguno, se usa un silencio de duración estimada.
"""
import os, subprocess, sys
import numpy as np
import scipy.io.wavfile as wf
from PIL import Image, ImageDraw
import make_reel as m

P, G, O, INK, MUTED, ON = m.PAPER, m.GREEN, m.OCHRE, m.INK, m.MUTED, m.ON_GREEN
CREAM = (243, 233, 210)
CARTBG = (217, 164, 65)  # fondo ocre del cartoon
pr = m.prog
SR, FPS, W, H = 44100, m.FPS, m.W, m.H
A = 'audio9/'


def load(name):
    sr, x = wf.read(A + name + '.wav')
    x = x.astype(np.float32)
    if x.ndim > 1:
        x = x.mean(1)
    x /= 32768.0
    if sr != SR:  # remuestreo lineal sencillo
        n = int(len(x) * SR / sr)
        x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)
    return x


def F(kind, size):
    return m.font(m.BODY, size, 400) if kind == 'body' else m.font(m.HEAD, size, int(kind[4:]))


def T(d, x, y, text, kind, size, color, bg, a, lh=None, rise=40, maxw=W - 2 * 96):
    return m.text_block(d, x, y, text, F(kind, size), color, bg, a, maxw=maxw,
                        lh=lh or (1.12 if kind != 'body' else 1.38), rise=rise)


def brand(d, fg):
    d.text((96, 250), 'Goat Science', font=F('head700', 40), fill=fg)


# ---------- línea de tiempo de audio ----------
LINES = {
    'g1': 'Tacho, ¿qué es la osteopontina? ¡Que la estoy perdiendo!',
    't1': 'Una proteína de tu leche. Y pierdes un tercio en cuatro meses.',
    't2': '¿Quién tiene más? ¿La cabra, la vaca o la mujer?',
    't3': 'La mujer: casi diez veces más que la cabra.',
    't4': 'Pero ojo: son veinte cabras de una sola granja.',
    't5': 'Y tener más no significa que la leche sea mejor.',
    't6': 'Mándaselo a alguien que ordeñe cabras.',
}


def clip(name):
    if os.path.exists(A + name + '.wav'):
        return load(name)
    print('FALTA', name, '(silencio estimado)')
    return np.zeros(int(len(LINES[name]) / 15 * SR), np.float32)


clips = {n: clip(n) for n in ['bleat_short', *LINES]}
dur = {k: len(v) / SR for k, v in clips.items()}
# (escena, margen final, [(clip, quién habla, retraso desde el clip anterior)])
PLAN = [('hook', 0.45, [('g1', 'goat', 0.0), ('bleat_short', 'goat', 0.05), ('t1', 'tacho', 0.15)]),
        ('q', 1.3, [('t2', 'tacho', 0.1)]),
        ('a', 1.0, [('t3', 'tacho', 0.1)]),
        ('but', 0.6, [('t4', 'tacho', 0.1), ('t5', 'tacho', 0.25)]),
        ('end', 1.8, [('t6', 'tacho', 0.1)])]
events, SC, cur = [], [], 0.0  # events: (inicio absoluto, clip, quién)
for sc, post, items in PLAN:
    t = cur
    for name, who, gap in items:
        t += gap
        events.append((t, name, who))
        t += dur[name]
    SC.append((sc, cur, t + post - cur))
    cur = t + post
TOTAL = cur
START = {name: st for st, name, _ in events}

track = np.zeros(int(TOTAL * SR) + SR, np.float32)
for st, name, who in events:
    i = int(st * SR)
    c = clips[name]
    if name.startswith('bleat'):
        c = 0.45 * c / max(1e-6, np.abs(c).max())
    elif np.abs(c).max() > 0:  # misma sonoridad (RMS de las partes con voz) para todas las frases
        fr = SR // 50
        e = np.array([np.sqrt((c[k:k + fr] ** 2).mean()) for k in range(0, len(c) - fr, fr)])
        c = c * (0.12 / max(1e-6, np.sqrt((e[e > 0.2 * e.max()] ** 2).mean())))
    track[i:i + len(c)] += c
track = np.tanh(track * 1.1) / np.tanh(1.1)  # limitador suave

# envolvente para la boca, por hablante
env = {'goat': np.zeros(int(TOTAL * FPS) + 2), 'tacho': np.zeros(int(TOTAL * FPS) + 2)}
for st, name, who in events:
    x = clips[name]
    hop = SR // FPS
    for k in range(len(x) // hop):
        fi = int(st * FPS) + k
        if fi < len(env[who]):
            env[who][fi] = max(env[who][fi], float(np.sqrt((x[k * hop:(k + 1) * hop] ** 2).mean())))
for w in env:
    e = env[w]
    if e.max() > 0:
        e /= max(1e-6, np.percentile(e[e > 0], 95))
    env[w] = np.clip(e, 0, 1)


def speaking(t):
    for st, name, who in events:
        if st - 0.05 <= t <= st + dur[name] + 0.1:
            return who, name
    return None, None


# ---------- cartoon ----------
CART = Image.open('/mnt/project-files/reels-trabajo/tacho_cartoon_majorera.png').convert('RGB')
CS = 820  # tamaño en pantalla
CX, CY = 130, 480
K = CS / 1000
CART = CART.resize((CS, CS), Image.LANCZOS)
# en coordenadas del PNG original (1000×1000)
MOUTH = {'tacho': (352, 697, 100), 'goat': (768, 857, 34)}


def mouth(d, who, k):
    x, y, w = MOUTH[who]
    h = (8 + 46 * k) if who == 'tacho' else (4 + 20 * k)
    if k < 0.08:
        return
    x, y, w, h = CX + x * K, CY + y * K, w * K, h * K
    d.ellipse((x - w * (0.55 + 0.2 * k), y - h / 2, x + w * (0.55 + 0.2 * k), y + h / 2),
              fill=(70, 30, 30), outline=(27, 34, 51), width=5)


def center(d, y, text, f, fill):
    d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)


def figures(d, y):
    # '35 → 23 mg/L'; la flecha se dibuja porque la fuente no la tiene
    f, arrow = F('head800', 150), 170
    a, b = d.textlength('35', font=f), d.textlength('23 mg/L', font=f)
    x = (W - a - arrow - b) / 2
    d.text((x, y), '35', font=f, fill=INK)
    d.text((x + a + arrow, y), '23 mg/L', font=f, fill=INK)
    x0, x1, my = x + a + 30, x + a + arrow - 30, y + 98
    d.line((x0, my, x1 - 20, my), fill=INK, width=16)
    d.polygon([(x1, my), (x1 - 44, my - 36), (x1 - 44, my + 36)], fill=INK)


def s_hook(t, T0):
    img = Image.new('RGB', (W, H), CARTBG)
    who, name = speaking(t + T0)
    img.paste(CART, (CX, CY))
    d = ImageDraw.Draw(img)
    # el nombre y el dato, visibles desde el primer fotograma
    center(d, 215, 'OSTEOPONTINA', F('head800', 104), G)
    figures(d, 325)
    if who:
        fi = int((t + T0) * FPS)
        mouth(d, who, env[who][min(fi, len(env[who]) - 1)])
    if name is None:  # entre frases se mantiene la última
        name = [e for e in events if e[0] <= t + T0][-1][1]
    spk = 'Cabra' if name in ('g1', 'bleat_short') else 'Tacho'
    line = LINES['g1' if name == 'bleat_short' else name]
    y0 = 1320
    fill = P if spk == 'Tacho' else (255, 255, 255)
    tx = CX + K * (352 if spk == 'Tacho' else 768)
    d.polygon([(tx - 40, y0 + 4), (tx + 40, y0 + 4), (tx, y0 - 60)], fill=fill)
    d.rounded_rectangle((70, y0, W - 70, y0 + 300), radius=36, fill=fill)
    d.text((110, y0 + 24), spk, font=F('head800', 46), fill=G if spk == 'Tacho' else (122, 74, 42))
    T(d, 110, y0 + 88, line, 'head700', 52, INK, fill, 1.0, rise=0, maxw=W - 220)
    return img


def s_q(t, T0):
    img = Image.new('RGB', (W, H), P); d = ImageDraw.Draw(img); brand(d, G)
    y = T(d, 92, 470, '¿Quién tiene más osteopontina en la leche?', 'head800', 96, G, P, 1.0, rise=0)
    y += 60
    for i, op in enumerate(['La cabra', 'La vaca', 'La mujer']):
        a = pr(t, 0.3 + 0.4 * i, 0.3)
        if a <= 0:
            continue
        oy = int((1 - a) * 30)
        d.rounded_rectangle((96, y + oy, W - 96, y + oy + 160), radius=30, fill=m.blend((255, 255, 255), P, a),
                            outline=m.blend(G, P, a), width=5)
        d.ellipse((126, y + oy + 30, 226, y + oy + 130), fill=m.blend(O, P, a))
        f = F('head800', 72)
        d.text((176 - d.textlength('ABC'[i], font=f) / 2, y + oy + 37), 'ABC'[i], font=f, fill=m.blend(INK, P, a))
        T(d, 260, y + oy + 42, op, 'head700', 66, INK, P, a, rise=0, maxw=700)
        y += 195
    D = [s for s in SC if s[0] == 'q'][0][2]
    if t > D - 1.4:
        left = 1 - max(0, min(1, (t - (D - 1.4)) / 1.4))
        d.rounded_rectangle((96, y + 60, 96 + max(20, int((W - 192) * left)), y + 76), radius=8, fill=O)
    return img


def s_a(t, T0):
    img = Image.new('RGB', (W, H), P); d = ImageDraw.Draw(img); brand(d, G)
    y = T(d, 90, 450, 'C) La mujer.', 'head800', 140, G, P, 1.0, rise=0, lh=1.0)
    y = T(d, 96, y + 40, 'Osteopontina en la leche, a los 5 meses o más del parto (mg/L)', 'head500', 52, INK, P,
          pr(t, 0.2, 0.3))
    y += 80
    for i, (lab, v) in enumerate([('Mujer', 205), ('Cabra', 23)]):
        g = pr(t, 0.4 + 0.3 * i, 0.8)
        col = O if i == 0 else G
        T(d, 96, y + 18, lab, 'head700', 56, INK, P, 1.0 if g > 0 else 0, rise=0, maxw=300)
        w = int(500 * v / 205 * g)
        if w > 2:
            d.rounded_rectangle((330, y, 330 + w, y + 110), radius=min(14, w // 2), fill=col)
        if g > 0.05:
            d.text((330 + w + 20, y + 14), str(int(round(v * g))), font=F('head800', 66), fill=col)
        y += 160
    y = T(d, 96, y + 20, 'La vaca: entre 15 y 30.', 'head700', 54, G, P, pr(t, 1.5, 0.4), rise=0)
    T(d, 96, y + 40, 'Mujer y vaca: otros estudios, citados en Ümit et al., Journal of Dairy Research 2026', 'body', 38,
      MUTED, P, pr(t, 1.5, 0.4), rise=0)
    return img


def s_but(t, T0):
    img = Image.new('RGB', (W, H), G); d = ImageDraw.Draw(img); brand(d, O)
    y = T(d, 90, 560, 'Pero ojo.', 'head800', 170, O, G, 1.0, rise=0, lh=1.0)
    y = T(d, 96, y + 60, '20 cabras Saanen de una sola granja.', 'head700', 84, ON, G, pr(t, 0.5, 0.4))
    T(d, 96, y + 60, 'Más osteopontina no significa mejor leche.', 'head800', 84, O, G,
      pr(t, START['t5'] - T0, 0.4))
    return img


def s_end(t, T0):
    img = Image.new('RGB', (W, H), G); d = ImageDraw.Draw(img); brand(d, O)
    y = T(d, 92, 560, 'Mándaselo a alguien que ordeñe cabras.', 'head800', 116, O, G, 1.0, rise=0)
    y = T(d, 96, y + 80, 'Un estudio sobre cabras cada semana, explicado en claro.', 'head700', 62, ON, G,
          pr(t, 0.8, 0.4))
    T(d, 96, y + 70, 'goatscience.ulpgc.es', 'head800', 76, O, G, pr(t, 1.2, 0.4), rise=0)
    return img


FN = {'hook': s_hook, 'q': s_q, 'a': s_a, 'but': s_but, 'end': s_end}


def frame(tt):
    for name, st, dd in SC:
        if st <= tt < st + dd:
            return FN[name](tt - st, st)
    name, st, dd = SC[-1]
    return FN[name](dd - 0.01, st)


if __name__ == '__main__':
    print('escenas', [(n, round(s, 2), round(d, 2)) for n, s, d in SC], 'total', round(TOTAL, 2))
    if len(sys.argv) > 1 and sys.argv[1] == 'frames':
        frame(1.0).save('f9_hook_0.png')
        for name, st, dd in SC:
            frame(st + dd - 0.05).save(f'f9_{name}_1.png')
        sys.exit()
    wf.write('audio9_mix.wav', SR, (track[:int(TOTAL * SR)] * 32767).astype(np.int16))
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'audio9_mix.wav',
                          '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '192k', '-shortest', 'video9_es.mp4'], stdin=subprocess.PIPE)
    for i in range(int(round(TOTAL * FPS))):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close()
    sys.exit(p.wait())
