"""Vídeos verticales del nº 7 (gancho nuevo): python3 make_reel7.py es|en|zh [frames]"""
import subprocess, sys, math
from PIL import Image, ImageDraw
import make_reel as m
import make_reel_zh as z

LANG = sys.argv[1]
P, G, O, INK, MUTED, ON = m.PAPER, m.GREEN, m.OCHRE, m.INK, m.MUTED, m.ON_GREEN
pr = m.prog

TXT = {
    'es': dict(h1=['Una cabra.', 'Sola.', '5 minutos.'], unit='balidos',
               q='¿Qué la calmó más?', opts=['Otra cabra', 'Alguien conocido', 'Un desconocido'], think='Piénsalo…',
               a='Los tres.', a2='Sin diferencias claras entre ellos.', bars=['Sola', 'Desconocido', 'Conocido', 'Otra cabra'],
               cap='Balidos en 5 minutos (media de 16 cabras)', src='Janicka et al., Animal 2026',
               but='Pero ojo.', b2='Todas hicieron primero la prueba en soledad.', b3='Quizá, simplemente, se acostumbraron.',
               end='Un estudio sobre cabras cada semana, explicado en claro.', follow='Síguenos', more='Resumen completo en'),
    'en': dict(h1=['One goat.', 'Alone.', '5 minutes.'], unit='bleats',
               q='What calmed it most?', opts=['Another goat', 'A familiar person', 'A stranger'], think='Think about it…',
               a='All three.', a2='No clear difference between them.', bars=['Alone', 'Stranger', 'Familiar', 'Goat'],
               cap='Bleats in 5 minutes (mean of 16 goats)', src='Janicka et al., Animal 2026',
               but='But note.', b2='Every goat did the alone test first.', b3='Maybe they simply got used to it.',
               end='One goat science paper a week, explained clearly.', follow='Follow us', more='Full summary at'),
    'zh': dict(h1=['一只山羊。', '独处。', '5 分钟。'], unit='声',
               q='什么最能让它平静？', opts=['另一只山羊', '熟悉的人', '陌生人'], think='先想一想……',
               a='三者都可以。', a2='彼此之间没有明显差别。', bars=['独处', '陌生人', '熟悉的人', '山羊'],
               cap='5 分钟内的叫声次数（16 只山羊平均）', src='Janicka et al., Animal 2026',
               but='但要注意。', b2='所有山羊都先做了独处测试。', b3='也许，它们只是习惯了。',
               end='每周一篇山羊科研论文，通俗解读。', follow='关注我们', more='完整解读：'),
}[LANG]

# Duración de cada escena = duración de su voz + margen
DUR = {'es': [4.144, 4.302, 3.022, 5.198, 3.552], 'en': [3.856, 4.414, 3.118, 4.974, 3.904],
       'zh': [3.056, 4.638, 2.736, 4.942, 3.456]}[LANG]
DUR = [round(DUR[0] + 0.5, 2), round(DUR[1] + 1.1, 2), round(DUR[2] + 2.2, 2), round(DUR[3] + 0.8, 2), round(DUR[4] + 1.6, 2)]


def is_cjk(s):
    return any('一' <= c <= '鿿' for c in s)


def F(kind, size):
    return m.font(m.BODY, size, 400) if kind == 'body' else m.font(m.HEAD, size, int(kind[4:]))


def T(d, x, y, text, kind, size, color, bg, a, lh=None, rise=40, maxw=m.W - 2 * 96):
    if LANG == 'zh' and is_cjk(text):
        f = z.zf({'head800': 'black', 'head700': 'bold', 'head500': 'med', 'body': 'serif'}[kind], size)
        return z.block(d, x, y, text, f, color, bg, a, maxw=maxw, lh=lh or (1.3 if kind != 'body' else 1.5), rise=rise)
    return m.text_block(d, x, y, text, F(kind, size), color, bg, a, maxw=maxw,
                        lh=lh or (1.12 if kind != 'body' else 1.38), rise=rise)


def tw(d, text, kind, size):
    if LANG == 'zh' and is_cjk(text):
        return d.textlength(text, font=z.zf({'head800': 'black', 'head700': 'bold', 'head500': 'med'}[kind], size))
    return d.textlength(text, font=F(kind, size))


def brand(d, bg, fg):
    d.text((96, 250), 'Goat Science', font=F('head700', 40), fill=fg)


def s1(t):  # gancho: todo visible desde el primer fotograma
    img = Image.new('RGB', (m.W, m.H), O); d = ImageDraw.Draw(img); brand(d, O, G)
    y = 470
    for i, ln in enumerate(TXT['h1']):
        y = T(d, 92, y, ln, 'head800', 150 if LANG != 'zh' else 140, INK, O, 1.0, rise=0, lh=1.08)
    # contador que corre desde el primer fotograma
    n = max(1, int(round(118 * pr(t, 0.0, DUR[0] - 1.2))))
    fnum = F('head800', 300)
    d.text((80, y + 40), str(n), font=fnum, fill=G)
    nx = 80 + d.textlength(str(n), font=fnum) + 30
    T(d, nx, y + 210, TXT['unit'], 'head700', 90, G, O, 1.0, rise=0, maxw=900)
    # ondas de balido
    by = y + 470
    for k in range(14):
        h = 30 + 90 * abs(math.sin(t * 9 + k * 0.7)) * (0.6 + 0.4 * math.sin(k * 1.3 + t * 3))
        x0 = 96 + k * 58
        d.rounded_rectangle((x0, by - h / 2, x0 + 30, by + h / 2), radius=15, fill=G)
    return img


def s2(t):  # pregunta con opciones: invita a comentar
    img = Image.new('RGB', (m.W, m.H), P); d = ImageDraw.Draw(img); brand(d, P, G)
    y = T(d, 92, 520, TXT['q'], 'head800', 120 if LANG != 'zh' else 100, G, P, 1.0, rise=0)
    y += 70
    for i, op in enumerate(TXT['opts']):
        a = pr(t, 0.25 + 0.55 * i, 0.35)
        if a <= 0:
            continue
        oy = int((1 - a) * 30)
        box = (96, y + oy, m.W - 96, y + oy + 170)
        d.rounded_rectangle(box, radius=30, fill=m.blend((255, 255, 255), P, a), outline=m.blend(G, P, a), width=5)
        d.ellipse((126, y + oy + 35, 226, y + oy + 135), fill=m.blend(O, P, a))
        d.text((158 if i != 1 else 160, y + oy + 42), 'ABC'[i], font=F('head800', 72), fill=m.blend(INK, P, a))
        T(d, 260, y + 45 + (6 if LANG == 'zh' else 0), op, 'head700', 66, INK, P, a, rise=0, maxw=700)
        y += 205
    # barra de "piénsalo" que se vacía
    a = pr(t, 1.9, 0.3)
    if a > 0:
        T(d, 96, y + 40, TXT['think'], 'head500', 56, MUTED, P, a, rise=0)
        left = 1 - max(0, min(1, (t - 2.0) / (DUR[1] - 2.0)))
        d.rounded_rectangle((96, y + 140, 96 + int((m.W - 192) * left), y + 156), radius=8, fill=O)
    return img


def s3(t):  # respuesta con gráfico
    img = Image.new('RGB', (m.W, m.H), P); d = ImageDraw.Draw(img); brand(d, P, G)
    y = T(d, 90, 470, TXT['a'], 'head800', 170 if LANG != 'zh' else 150, G, P, pr(t, 0.0, 0.3), rise=30, lh=1.0)
    y = T(d, 96, y + (75 if LANG == 'zh' else 45), TXT['a2'], 'head500', 60, INK, P, pr(t, 0.5, 0.4))
    y += 80
    vals = [118, 73, 46, 47]
    labw = 400
    for i, (lab, v) in enumerate(zip(TXT['bars'], vals)):
        g = pr(t, 0.7 + 0.25 * i, 0.9)
        T(d, 96, y + 18, lab, 'head700', 48, INK, P, 1.0 if g > 0 else 0, rise=0, maxw=labw)
        w = int((m.W - 96 - 96 - labw - 140) * v / 118 * g)
        col = O if i == 0 else G
        if w > 2:
            d.rounded_rectangle((96 + labw, y, 96 + labw + w, y + 90), radius=14, fill=col)
        if g > 0.05:
            d.text((96 + labw + w + 20, y + 10), str(int(round(v * g))), font=F('head800', 64), fill=col)
        y += 130
    T(d, 96, y + 20, TXT['cap'], 'body', 42, MUTED, P, pr(t, 1.6, 0.5), rise=0)
    T(d, 96, y + 90, TXT['src'], 'body', 38, MUTED, P, pr(t, 1.6, 0.5), rise=0)
    return img


def s4(t):  # el giro honesto
    img = Image.new('RGB', (m.W, m.H), G); d = ImageDraw.Draw(img); brand(d, G, O)
    y = T(d, 90, 600, TXT['but'], 'head800', 170 if LANG != 'zh' else 150, O, G, pr(t, 0.0, 0.3), rise=30, lh=1.0)
    y = T(d, 96, y + 60, TXT['b2'], 'head700', 76 if LANG != 'zh' else 72, ON, G, pr(t, 0.7, 0.5))
    T(d, 96, y + 60, TXT['b3'], 'body', 64, ON, G, pr(t, DUR[3] * 0.55, 0.5))
    return img


def s5(t):  # llamada a la acción
    img = Image.new('RGB', (m.W, m.H), G); d = ImageDraw.Draw(img); brand(d, G, O)
    y = T(d, 96, 600, TXT['end'], 'head700', 88 if LANG != 'zh' else 84, ON, G, pr(t, 0.0, 0.4))
    a = pr(t, 0.5, 0.4)
    bw = tw(d, TXT['follow'], 'head800', 80) + 120
    by = y + 80 + int((1 - a) * 30)
    d.rounded_rectangle((96, by, 96 + bw, by + 150), radius=75, fill=m.blend(O, G, a))
    T(d, 156, by + 28 + (4 if LANG == 'zh' else 0), TXT['follow'], 'head800', 80, INK, O, a, rise=0)
    y = by + 230
    T(d, 96, y, TXT['more'], 'body', 52, ON, G, pr(t, 1.0, 0.5), rise=0)
    m.text_block(d, 96, y + 75, 'goatscience.ulpgc.es', F('head800', 78), O, G, pr(t, 1.2, 0.5), rise=0)
    return img


FNS = [s1, s2, s3, s4, s5]
SCENES = [(f'{LANG}{i+1}', fn, DUR[i]) for i, fn in enumerate(FNS)]

if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[2] == 'frames':
        for name, fn, dur in SCENES:
            fn(0).save(f'frame0_{name}.png')
            fn(dur - 0.05).save(f'frame_{name}.png')
    else:
        for name, fn, dur in SCENES:
            m.render_scene(name, fn, dur)
        with open(f'list_{LANG}.txt', 'w') as fh:
            for name, _, _ in SCENES:
                fh.write(f"file '{name}.mp4'\n")
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'list_{LANG}.txt',
                        '-c', 'copy', f'video_{LANG}.mp4'], check=True)
        print('ok', LANG, sum(DUR))
