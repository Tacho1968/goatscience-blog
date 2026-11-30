"""Vídeos verticales del nº 5 en tres idiomas: python3 make_reel5.py es|en|zh [frames]"""
import subprocess, sys
from PIL import Image, ImageDraw
import make_reel as m
import make_reel_zh as z

LANG = sys.argv[1]
P, G, O, INK, MUTED, ON = m.PAPER, m.GREEN, m.OCHRE, m.INK, m.MUTED, m.ON_GREEN
pr = m.prog

TXT = {
    'es': dict(label='Goat Science  nº 5', s1a='muestras de heces', s1b='de cabritos de 61 granjas lecheras de Australia.',
               s2t='Cryptosporidium y Giardia', s2s='Dos parásitos intestinales',
               s2b='Causan diarrea en cabritos. Algunos tipos también pueden infectar a personas.',
               s3q='¿Cuántos los llevaban?', s3a='Pocos.', s3b='Pero concentrados en unas pocas granjas, y sobre todo en los cabritos más jóvenes.',
               s4q='¿Y para las personas?', s4a='Casi todos, tipos de rumiantes.', s4b='Algunos con potencial zoonótico: lávate las manos al manejar cabritos.',
               s5a='Un artículo científico sobre cabras, cada semana, explicado en claro.', s5b='Resumen completo en',
               dur=[5.6, 4.8, 7.3, 7.7, 4.2], r3=(1.78, 2.74), r4=(1.86, 4.65)),
    'en': dict(label='Goat Science  No. 5', s1a='faecal samples', s1b='from young goats in 61 Australian dairy herds.',
               s2t='Cryptosporidium and Giardia', s2s='Two gut parasites',
               s2b='They cause diarrhoea in kids. Some types can also infect people.',
               s3q='How many carried them?', s3a='Few.', s3b='But they clustered in a handful of herds, mostly in the youngest kids.',
               s4q='And the risk to people?', s4a='Mostly ruminant-adapted types.', s4b='Some have zoonotic potential: wash your hands after handling kids.',
               s5a='One goat science paper a week, explained clearly.', s5b='Full summary at',
               dur=[5.9, 4.4, 7.8, 7.7, 4.2], r3=(2.26, 3.21), r4=(1.79, 4.69)),
    'zh': dict(label='Goat Science  第 5 期', s1a='份粪便样品', s1b='来自澳大利亚 61 个奶山羊场的幼龄山羊。',
               s2t='隐孢子虫和贾第虫', s2s='Cryptosporidium · Giardia',
               s2b='两种肠道寄生虫，会引起羔羊腹泻，部分类型也能感染人。',
               s3q='有多少山羊携带？', s3a='很少。', s3b='但集中在少数羊场，而且主要是最小的羔羊。',
               s4q='对人有风险吗？', s4a='几乎都是适应反刍动物的类型。', s4b='少数具有人兽共患潜力：接触羔羊后要洗手。',
               s5a='每周一篇山羊科研论文，通俗解读。', s5b='完整解读：',
               dur=[5.8, 5.1, 6.9, 7.3, 4.2], r3=(2.09, 3.14), r4=(1.84, 4.6)),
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
    n = int(round(386 * pr(t, 0.3, 1.8)))
    d.text((80, 600), str(n), font=m.font(m.HEAD, 320, 800), fill=O)
    y = T(d, 96, 980, TXT['s1a'], 'head700', 100, ON, G, pr(t, 1.2, 0.6))
    T(d, 96, y + 50, TXT['s1b'], 'body', 58, ON, G, pr(t, 1.9, 0.7))
    return img


def s2(t):
    img, d = base(P, G)
    y = T(d, 96, 620, TXT['s2t'], 'head800', 100 if LANG != 'zh' else 110, G, P, pr(t, 0.1, 0.6))
    y = T(d, 96, y + 10, TXT['s2s'], 'head500', 60, MUTED, P, pr(t, 0.5, 0.6))
    d.rectangle((96, y + 50, 96 + int(160 * pr(t, 0.9, 0.6)), y + 58), fill=O)
    T(d, 96, y + 120, TXT['s2b'], 'body', 56, INK, P, pr(t, 1.3, 0.7))
    return img


def s3(t):
    img, d = base(P, G)
    a, b = TXT['r3']
    y = T(d, 96, 620, TXT['s3q'], 'head700', 92, MUTED, P, pr(t, 0.1, 0.6))
    y = T(d, 90, y + 100, TXT['s3a'], 'head800', 170, G, P, pr(t, a, 0.5))
    T(d, 96, y + 40, TXT['s3b'], 'body', 58, INK, P, pr(t, b, 0.6))
    return img


def s4(t):
    img, d = base(P, G)
    a, b = TXT['r4']
    y = T(d, 96, 560, TXT['s4q'], 'head700', 84, MUTED, P, pr(t, 0.1, 0.6))
    y = T(d, 90, y + 80, TXT['s4a'], 'head800', 96 if LANG == 'en' else 112, G, P, pr(t, a, 0.6))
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
