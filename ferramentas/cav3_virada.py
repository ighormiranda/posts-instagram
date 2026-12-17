# Teste "molde virada" (Ighor, 16/12/2026): capa com foto nas duas metades, frase branca em serifa
# com sombra (sem itálico colorido), linha lima fina no meio e crédito em caixa alta nos cantos de cima.
# O slide 2 também leva foto nas duas metades (usa a tela normal do cav3). O resto é o cav3_10 (10 slides).
# Uso: python3 ferramentas/cav3_virada.py roteiro.json pasta_saida ferramentas
# No roteiro, a tela 1 leva "foto_cima", "foto_baixo", "cima", "baixo" (sem *destaque*) e "credito" opcional.
import sys, json, os, subprocess
sys.path.insert(0, sys.argv[3]); import cav3
from PIL import Image, ImageDraw, ImageFilter

W, H, M = cav3.W, cav3.H, cav3.M


def capa(t, out):
    im = Image.new('RGB', (W, H), cav3.PRETO)
    h = (H - 4) // 2
    for i, k in enumerate(('cima', 'baixo')):
        y0 = 0 if i == 0 else h + 4
        im.paste(cav3.foto(t['foto_' + k], W, h, t.get('cy_' + k, 0.3)), (0, y0))
        cav3.gradiente(im, 0, y0 + h - 360, W, y0 + h, 215)
    if t.get('topo', True):
        sombra_topo = Image.new('L', (1, 170))
        for y in range(170):
            sombra_topo.putpixel((0, y), int(150 * (1 - y / 170)))
        im.paste(Image.new('RGB', (W, 170), cav3.PRETO), (0, 0), sombra_topo.resize((W, 170)))
    d = ImageDraw.Draw(im)
    d.rectangle((0, h, W, h + 4), fill=cav3.LIMA)
    # cantos
    fc = cav3.SANS(22)
    for j, l in enumerate(('@O.IGHORMIRANDA', 'IGHOR MIRANDA')):
        d.text((110, 70 + j * 28), l, font=fc, fill=(235, 235, 230))
    for j, l in enumerate(('MARKETING COM IA', 'PARA EMPRESÁRIOS')):
        d.text((W - 110 - d.textlength(l, font=fc), 70 + j * 28), l, font=fc, fill=(235, 235, 230))
    # frases: serifa branca grande com sombra
    camada = Image.new('L', (W, H), 0); dc = ImageDraw.Draw(camada)
    textos = []
    for i, k in enumerate(('cima', 'baixo')):
        y0 = 0 if i == 0 else h + 4
        tam = 64
        while True:
            f = cav3.SER(tam); lh = int(tam * 1.18)
            ls = cav3.quebra(d, cav3.palavras(t[k].replace('*', '')), f, f, W - 2 * M - 40)
            if len(ls) <= 3 or tam <= 56: break
            tam -= 2
        topo = y0 + h - 70 - len(ls) * lh
        for n, l in enumerate(ls):
            s = ' '.join(w for w, _ in l)
            x = (W - d.textlength(s, font=f)) / 2; y = topo + n * lh
            textos.append((x, y, s, f))
            dc.text((x + 3, y + 4), s, font=f, fill=255)
    camada = camada.filter(ImageFilter.GaussianBlur(6))
    im.paste(Image.new('RGB', (W, H), (0, 0, 0)), (0, 0), camada.point(lambda v: int(v * 0.85)))
    d = ImageDraw.Draw(im)
    for x, y, s, f in textos:
        d.text((x, y), s, font=f, fill=(250, 250, 246))
    if t.get('credito'):
        fm = cav3.MONO(17)
        d.text((W - M - d.textlength(t['credito'], font=fm), H - 40), t['credito'], font=fm, fill=(225, 225, 220), stroke_width=2, stroke_fill=cav3.PRETO)
    im.save(out, quality=92)


r = json.load(open(sys.argv[1])); out = sys.argv[2]
subprocess.run([sys.executable, os.path.join(sys.argv[3], 'cav3_10.py')] + sys.argv[1:4], check=True)
capa(r['telas'][0], os.path.join(out, f"{r['id']}10_slide01.jpg"))
print('ok capa virada')
