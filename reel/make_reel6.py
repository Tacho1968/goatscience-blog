"""Vídeos verticales del nº 6 en tres idiomas: python3 make_reel5.py es|en|zh [frames]"""
import subprocess, sys
from PIL import Image, ImageDraw
import make_reel as m
import make_reel_zh as z

LANG = sys.argv[1]
P, G, O, INK, MUTED, ON = m.PAPER, m.GREEN, m.OCHRE, m.INK, m.MUTED, m.ON_GREEN
pr = m.prog

TXT = {
    'es': dict(label='Goat Science  nº 6', num=84, numfmt='{} %', s1a='de aciertos', s1b='Un NIR de bolsillo buscando mastitis subclínica en leche de cabra.',
               s2t='NIR de mano', s2s='228 muestras de 114 cabras (Italia)',
               s2b='Lee la leche a través del tubo, sin preparación, y un algoritmo la clasifica en segundos.',
               s3q='¿Detecta la inflamación?', s3a='Casi 7 de cada 10', s3b='medias ubres inflamadas, y 9 de cada 10 sanas.',
               s4q='¿Sustituye al laboratorio?', s4a='No.', s4b='Sirve como primer cribado en la granja. Estudio pequeño y exploratorio.',
               s5a='Un artículo científico sobre cabras, cada semana, explicado en claro.', s5b='Resumen completo en',
               dur=[6.9, 4.7, 6.5, 5.2, 4.2], r3=(1.95, 4.58), r4=(2.07, 2.75)),
    'en': dict(label='Goat Science  No. 6', num=84, numfmt='{}%', s1a='correct', s1b='A pocket NIR scanner looking for subclinical mastitis in goat milk.',
               s2t='Handheld NIR', s2s='228 samples from 114 goats (Italy)',
               s2b='It reads milk through the tube, with no preparation, and an algorithm classifies it in seconds.',
               s3q='Does it detect inflammation?', s3a='Nearly 7 in 10', s3b='inflamed udder halves, and 9 in 10 healthy ones.',
               s4q='Does it replace the lab?', s4a='No.', s4b='It works as a first screen on the farm. A small, exploratory study.',
               s5a='One goat science paper a week, explained clearly.', s5b='Full summary at',
               dur=[6.7, 4.4, 7.2, 5.6, 4.2], r3=(2.34, 5.02), r4=(2.13, 3.05)),
    'zh': dict(label='Goat Science  第 6 期', num=84, numfmt='{}%', s1a='的正确率', s1b='用手持式近红外光谱仪检测山羊奶中的隐性乳房炎。',
               s2t='手持式近红外光谱仪', s2s='意大利 · 114 只山羊 · 228 份奶样',
               s2b='隔着样品管直接读取羊奶，无需处理，算法几秒内完成分类。',
               s3q='能发现炎症吗？', s3a='近七成', s3b='发炎的半侧乳房被识别出来，健康的则有九成。',
               s4q='能取代实验室吗？', s4a='不能。', s4b='适合在牧场上做初步筛查。这是一项小规模的探索性研究。',
               s5a='每周一篇山羊科研论文，通俗解读。', s5b='完整解读：',
               dur=[7.5, 4.8, 6.9, 5.9, 4.2], r3=(1.86, 4.94), r4=(2.09, 2.94)),
}[LANG]


def T(d, x, y, text, kind, size, color, bg, a, lh=None, rise=40):
    """kind: head800/head700/head500/body. En chino usa Noto CJK."""
    if LANG == 'zh' and any('一' <= c <= '鿿' for c in text):
        f = z.zf({'head800': 'black', 'head700': 'bold', 'head500': 'med', 'body': 'serif'}[kind], size)
        return z.block(d, x, y, text, f, color, bg, a, lh=lh or (1.3 if kind != 'body' else 1.5), rise=rise)
    if kind == 'body':
        f = m.font(m.BODY, size, 400)
    else:
        f = m.font(m.HEAD, size, int(kind[4:]))
    return m.text_block(d, x, y, text, f, color, bg, a, lh=lh or (1.15 if kind != 'body' else 1.38), rise=rise)


def base(bg, fg):
    img = Image.new('RGB', (m.W, m.H), bg); d = ImageDraw.Draw(img)
    T(d, 96, 250, TXT['label'], 'head700', 40, fg, bg, 1.0, rise=0)
    return img, d


def s1(t):
    img, d = base(G, O)
    n = int(round(TXT['num'] * pr(t, 0.3, 1.8)))
    d.text((80, 600), TXT['numfmt'].format(n), font=m.font(m.HEAD, 320, 800), fill=O)
    y = T(d, 96, 980, TXT['s1a'], 'head700', 100, ON, G, pr(t, 1.2, 0.6))
    T(d, 96, y + 50, TXT['s1b'], 'body', 58, ON, G, pr(t, 1.9, 0.7))
    return img


def s2(t):
    img, d = base(P, G)
    y = T(d, 96, 620, TXT['s2t'], 'head800', 110 if LANG != 'zh' else 96, G, P, pr(t, 0.1, 0.6))
    y = T(d, 96, y + 10, TXT['s2s'], 'head500', 60, MUTED, P, pr(t, 0.5, 0.6))
    d.rectangle((96, y + 50, 96 + int(160 * pr(t, 0.9, 0.6)), y + 58), fill=O)
    T(d, 96, y + 120, TXT['s2b'], 'body', 56, INK, P, pr(t, 1.3, 0.7))
    return img


def s3(t):
    img, d = base(P, G)
    a, b = TXT['r3']
    y = T(d, 96, 620, TXT['s3q'], 'head700', 92, MUTED, P, pr(t, 0.1, 0.6))
    y = T(d, 90, y + 100, TXT['s3a'], 'head800', 130 if LANG != 'zh' else 150, G, P, pr(t, a, 0.5))
    T(d, 96, y + 40, TXT['s3b'], 'body', 58, INK, P, pr(t, b, 0.6))
    return img


def s4(t):
    img, d = base(P, G)
    a, b = TXT['r4']
    y = T(d, 96, 560, TXT['s4q'], 'head700', 84, MUTED, P, pr(t, 0.1, 0.6))
    y = T(d, 90, y + 80, TXT['s4a'], 'head800', 170, G, P, pr(t, a, 0.6))
    d.rectangle((96, y + 50, 96 + int(160 * pr(t, a + 0.5, 0.5)), y + 58), fill=O)
    T(d, 96, y + 120, TXT['s4b'], 'body', 56, INK, P, pr(t, b, 0.6))
    return img


def s5(t):
    img, d = base(G, O)
    T(d, 96, 600, TXT['s5a'], 'head700', 84 if LANG != 'zh' else 80, ON, G, pr(t, 0.1, 0.6))
    T(d, 96, 1120, TXT['s5b'], 'body', 56, ON, G, pr(t, 1.0, 0.6))
    m.text_block(d, 96, 1200, 'goatscience.ulpgc.es', m.font(m.HEAD, 80, 800), O, G, pr(t, 1.4, 0.6))
    return img


SCENES = [(f'{LANG}{i+1}', fn, TXT['dur'][i]) for i, fn in enumerate([s1, s2, s3, s4, s5])]

if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[2] == 'frames':
        for name, fn, dur in SCENES:
            fn(dur - 0.05).save(f'frame_{name}.png')
    else:
        for name, fn, dur in SCENES:
            m.render_scene(name, fn, dur)
        with open(f'list_{LANG}.txt', 'w') as fh:
            for name, _, _ in SCENES:
                fh.write(f"file '{name}.mp4'\n")
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'list_{LANG}.txt',
                        '-c', 'copy', f'video_{LANG}.mp4'], check=True)
        print('ok', LANG)
