"""Reel del nº 8 (fiebre Q): gancho en diálogo entre Tacho y la cabra (cartoon animado).

Uso: python3 make_reel8.py [frames]

Audios en audio8/ (WAV): g1 y g2 (voz de la cabra), bleat y bleat_short (balidos),
t_hook y n1…n5 (voz clonada de Tacho, Voicebox/Qwen3-TTS con seseo).
"""
import math, subprocess, sys
import numpy as np
import scipy.io.wavfile as wf
from PIL import Image, ImageDraw
import make_reel as m

P, G, O, INK, MUTED, ON = m.PAPER, m.GREEN, m.OCHRE, m.INK, m.MUTED, m.ON_GREEN
CREAM = (243, 233, 210)
CARTBG = (217, 164, 65)  # fondo ocre del cartoon
pr = m.prog
SR, FPS, W, H = 44100, m.FPS, m.W, m.H
A = 'audio8en/'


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
# (escena, clip, quién habla, retraso desde el clip anterior)
HOOK = [('bleat_short', 'goat', 0.0), ('g1', 'goat', 0.05), ('t_hook', 'tacho', 0.25),
        ('g2', 'goat', 0.3), ('bleat', 'goat', 0.4)]
clips = {n: load(n) for n in ['bleat_short', 'g1', 't_hook', 'g2', 'bleat', 'n1', 'n2', 'n3', 'n4', 'n5']}
dur = {k: len(v) / SR for k, v in clips.items()}
D5A = len(load('n5a')) / SR  # 'Vacuna… paridera.' (primera parte de n5)

events = []  # (inicio absoluto, clip, quién)
t = 0.0
for name, who, gap in HOOK:
    t += gap
    events.append((t, name, who))
    t += dur[name]
SC = [('hook', 0.0, t + 0.35)]
cur = SC[0][2]
# escenas narradas: (nombre, clip, margen antes, margen después)
for name, clip, pre, post in [('q', 'n1', 0.2, 2.2), ('a', 'n2', 0.2, 0.9), ('data', 'n3', 0.2, 0.9),
                              ('but', 'n4', 0.2, 0.9), ('end', 'n5', 0.2, 2.2)]:
    events.append((cur + pre, clip, 'tacho'))
    SC.append((name, cur, pre + dur[clip] + post))
    cur += pre + dur[clip] + post
TOTAL = cur

track = np.zeros(int(TOTAL * SR) + SR, np.float32)
for st, name, who in events:
    i = int(st * SR)
    c = clips[name]
    if name.startswith('bleat'):
        c = 0.45 * c / max(1e-6, np.abs(c).max())
    else:  # misma sonoridad (RMS de las partes con voz) para todas las frases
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
        e /= np.percentile(e[e > 0], 95)
    env[w] = np.clip(e, 0, 1)


def speaking(t):
    for st, name, who in events:
        if st - 0.05 <= t <= st + dur[name] + 0.1:
            return who, name
    return None, None


# ---------- cartoon ----------
CART = Image.open('/mnt/project-files/reels-trabajo/tacho_cartoon_majorera.png').convert('RGB')
CS = 1000  # tamaño en pantalla
CX, CY = 40, 330
CART = CART.resize((CS, CS), Image.LANCZOS)
# en coordenadas del PNG original (1000×1000)
MOUTH = {'tacho': (352, 697, 100), 'goat': (768, 857, 34)}
GOAT_BOX = (585, 530, 960, 985)
GOAT = CART.crop(GOAT_BOX)


def mouth(d, who, k):
    x, y, w = MOUTH[who]
    h = (8 + 46 * k) if who == 'tacho' else (4 + 20 * k)
    if k < 0.08:
        return
    x, y = CX + x, CY + y
    d.ellipse((x - w * (0.55 + 0.2 * k), y - h / 2, x + w * (0.55 + 0.2 * k), y + h / 2),
              fill=(70, 30, 30), outline=(27, 34, 51), width=5)


SUBS = {
    'g1': ('Goat', 'Tacho, if you vaccinate all of us… will Q fever go away?'),
    't_hook': ('Tacho', 'Well, look: in two Murciano-Granadina herds it almost disappeared within two years.'),
    'g2': ('Goat', 'Almost?'),
    'bleat': ('Goat', 'Almost?'),
    'bleat_short': ('Goat', 'Tacho, if you vaccinate all of us… will Q fever go away?'),
}


def s_hook(t, T0):
    img = Image.new('RGB', (W, H), CARTBG)
    who, name = speaking(t + T0)
    img.paste(CART, (CX, CY))
    d = ImageDraw.Draw(img)
    brand(d, G)
    fi = int((t + T0) * FPS)
    if who:
        mouth(d, who, env[who][min(fi, len(env[who]) - 1)])
    # subtítulo siempre visible (desde el fotograma 0)
    if name is None:
        # entre frases: mantener la última
        prev = [e for e in events if e[0] <= t + T0]
        name = prev[-1][1] if prev else 'g1'
    spk, line = SUBS[name]
    y0 = 1360
    fill = P if spk == 'Tacho' else (255, 255, 255)
    tx = CX + (352 if spk == 'Tacho' else 768)  # cola del bocadillo hacia quien habla
    d.polygon([(tx - 40, y0 + 4), (tx + 40, y0 + 4), (tx, y0 - 60)], fill=fill)
    fs = 60 if len(m.wrap(d, line, F('head700', 60), W - 220)) <= 2 else 52  # 3+ líneas: letra algo menor
    nl = len(m.wrap(d, line, F('head700', fs), W - 220))
    bh = max(300, int(92 + nl * fs * 1.18 + 40))  # el globo crece con el texto
    d.rounded_rectangle((70, y0, W - 70, y0 + bh), radius=36, fill=fill)
    d.text((110, y0 + 30), spk, font=F('head800', 46), fill=G if spk == 'Tacho' else (122, 74, 42))
    T(d, 110, y0 + 92, line, 'head700', fs, INK, P, 1.0, rise=0, maxw=W - 220)
    return img


def s_q(t, T0):
    img = Image.new('RGB', (W, H), P); d = ImageDraw.Draw(img); brand(d, G)
    y = T(d, 92, 470, 'Before vaccination, where was the bacterium found most?', 'head800', 96, G, P, 1.0, rise=0)
    y += 60
    for i, op in enumerate(['In the milk', 'In the faeces', 'In the nose']):
        a = pr(t, 0.3 + 0.5 * i, 0.35)
        if a <= 0:
            continue
        oy = int((1 - a) * 30)
        d.rounded_rectangle((96, y + oy, W - 96, y + oy + 160), radius=30, fill=m.blend((255, 255, 255), P, a),
                            outline=m.blend(G, P, a), width=5)
        d.ellipse((126, y + oy + 30, 226, y + oy + 130), fill=m.blend(O, P, a))
        d.text((158 if i != 1 else 160, y + oy + 37), 'ABC'[i], font=F('head800', 72), fill=m.blend(INK, P, a))
        T(d, 260, y + oy + 42, op, 'head700', 66, INK, P, a, rise=0, maxw=700)
        y += 195
    D = [s for s in SC if s[0] == 'q'][0][2]
    a = pr(t, D - 2.4, 0.3)
    if a > 0:
        T(d, 96, y + 40, 'Think about it…', 'head500', 56, MUTED, P, a, rise=0)
        left = 1 - max(0, min(1, (t - (D - 2.2)) / 2.2))
        d.rounded_rectangle((96, y + 140, 96 + int((W - 192) * left), y + 156), radius=8, fill=O)
    return img


def s_a(t, T0):
    img = Image.new('RGB', (W, H), P); d = ImageDraw.Draw(img); brand(d, G)
    y = T(d, 90, 470, 'C) In the nose.', 'head800', 140, G, P, pr(t, 0.0, 0.3), rise=30, lh=1.0)
    y = T(d, 96, y + 40, 'PCR-positive animals before vaccination, by sample', 'head500', 52, INK, P,
          pr(t, 0.4, 0.4))
    y += 70
    labw = 330
    for i, (lab, v) in enumerate([('Nose', 41), ('Vagina', 34), ('Faeces', 28), ('Milk', 3)]):
        g = pr(t, 0.6 + 0.25 * i, 0.9)
        T(d, 96, y + 18, lab, 'head700', 52, INK, P, 1.0 if g > 0 else 0, rise=0, maxw=labw)
        w = int((W - 96 - 96 - labw - 190) * v / 41 * g)
        col = O if i == 0 else G
        if w > 2:
            d.rounded_rectangle((96 + labw, y, 96 + labw + w, y + 90), radius=14, fill=col)
        if g > 0.05:
            d.text((96 + labw + w + 20, y + 10), f'{int(round(v * g))} %', font=F('head800', 60), fill=col)
        y += 130
    T(d, 96, y + 30, 'Toledo-Perona et al., BMC Microbiology 2026', 'body', 38, MUTED, P, pr(t, 1.6, 0.5), rise=0)
    return img


def s_data(t, T0):
    img = Image.new('RGB', (W, H), P); d = ImageDraw.Draw(img); brand(d, G)
    y = T(d, 92, 470, 'After vaccinating the whole herd', 'head800', 96, G, P, 1.0, rise=0)
    y = T(d, 96, y + 20, 'PCR-positive goats', 'head500', 54, INK, P, pr(t, 0.2, 0.4))
    y += 60
    vals = [('Before', 52), ('Vacc.', 15), ('Kidding', 14), ('Year 2', 3)]
    base = y + 560
    bw, gap = 180, 46
    for i, (lab, v) in enumerate(vals):
        g = pr(t, 0.5 + 0.45 * i, 0.8)
        x0 = 110 + i * (bw + gap)
        h = int(520 * v / 52 * g)
        col = O if i == 0 else G
        if h > 2:
            d.rounded_rectangle((x0, base - h, x0 + bw, base), radius=16, fill=col)
        if g > 0.05:
            txt = f'{int(round(v * g))} %'
            d.text((x0 + bw / 2 - d.textlength(txt, font=F('head800', 56)) / 2, base - h - 74), txt,
                   font=F('head800', 56), fill=col)
            d.text((x0 + bw / 2 - d.textlength(lab, font=F('head700', 38)) / 2, base + 18), lab,
                   font=F('head700', 38), fill=INK)
    T(d, 96, base + 100, 'Last visit: the environment tested negative.', 'head700', 56, G, P,
      pr(t, 9.6, 0.5), rise=0)
    return img


def s_but(t, T0):
    img = Image.new('RGB', (W, H), G); d = ImageDraw.Draw(img); brand(d, O)
    y = T(d, 90, 560, 'But note.', 'head800', 170, O, G, pr(t, 0.0, 0.3), rise=30, lh=1.0)
    y = T(d, 96, y + 60, 'There was no unvaccinated herd to compare with.', 'head700', 76, ON, G, pr(t, 0.6, 0.5))
    y = T(d, 96, y + 50, 'And by the end, almost all the goats in one of the herds had been replaced.', 'body', 62, ON, G,
          pr(t, 4.0, 0.5))
    T(d, 96, y + 50, 'That is why: “almost”.', 'head800', 80, O, G, pr(t, 8.0, 0.4))
    return img


def s_end(t, T0):
    img = Image.new('RGB', (W, H), G); d = ImageDraw.Draw(img); brand(d, O)
    y = T(d, 96, 470, 'Vaccinate the whole herd.', 'head800', 76, O, G, pr(t, 0.0, 0.4))
    y = T(d, 96, y + 16, 'Revaccinate every year.', 'head800', 76, O, G, pr(t, 0.2 + 0.38 * D5A, 0.4))
    y = T(d, 96, y + 16, 'Keep the kidding area clean.', 'head800', 76, O, G, pr(t, 0.2 + 0.70 * D5A, 0.4))
    y = T(d, 96, y + 70, 'One goat science paper a week, explained clearly.', 'head700', 66, ON, G,
          pr(t, D5A + 0.5, 0.4))
    a = pr(t, D5A + 3.6, 0.4)
    bw = d.textlength('Follow us', font=F('head800', 80)) + 120
    by = y + 60 + int((1 - a) * 30)
    d.rounded_rectangle((96, by, 96 + bw, by + 150), radius=75, fill=m.blend(O, G, a))
    T(d, 156, by + 28, 'Follow us', 'head800', 80, INK, O, a, rise=0)
    y = by + 210
    T(d, 96, y, 'Full summary at', 'body', 50, ON, G, pr(t, D5A + 4.1, 0.5), rise=0)
    m.text_block(d, 96, y + 70, 'goatscience.ulpgc.es', F('head800', 76), O, G, pr(t, D5A + 4.3, 0.5), rise=0)
    return img


FN = {'hook': s_hook, 'q': s_q, 'a': s_a, 'data': s_data, 'but': s_but, 'end': s_end}


def frame(tt):
    for name, st, dd in SC:
        if st <= tt < st + dd:
            return FN[name](tt - st, st)
    name, st, dd = SC[-1]
    return FN[name](dd - 0.01, st)


if __name__ == '__main__':
    print('escenas', [(n, round(s, 2), round(d, 2)) for n, s, d in SC], 'total', round(TOTAL, 2))
    if len(sys.argv) > 1 and sys.argv[1] == 'frames':
        for name, st, dd in SC:
            frame(st).save(f'f8vo_{name}_0.png')
            frame(st + dd - 0.05).save(f'f8vo_{name}_1.png')
        frame(SC[0][2] * 0.3).save('f8vo_hook_mid.png')
        sys.exit()
    wf.write('audio8_mix_envo.wav', SR, (track[:int(TOTAL * SR)] * 32767).astype(np.int16))
    n = int(round(TOTAL * FPS))
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'audio8_mix_envo.wav',
                          '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '192k', '-shortest', 'video8_en_voz.mp4'], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close()
    sys.exit(p.wait())
