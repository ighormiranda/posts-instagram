"""Post estático do @o.ighormiranda: foto do Ighor em tela cheia + frase em serifa embaixo.
Entra entre dois carrosséis na grade (C, E, C, E, C), para os carrosséis não disputarem entre si.
Uso: python3 estatica.py lista.json pasta_saida
lista.json: [{"id":"e0309a", "foto":"pasta/arquivo.jpg", "frase":"Linha com *destaque*", "cy":0.3}]
A frase quebra sozinha; *trecho* sai em itálico verde. Texto fica entre y=820 e y=1250 (zona segura)."""
import sys, os, json
from PIL import Image, ImageDraw, ImageFont, ImageOps
W, H = 1080, 1350
BASE = os.path.dirname(os.path.abspath(__file__))
FOT = os.path.join(BASE, '..', 'fotos') + '/'
FN = os.path.join(BASE, 'fonts') + '/'
LM = (154, 224, 76)
serif = lambda s: ImageFont.truetype(FN + 'ebg.ttf', s)
serifi = lambda s: ImageFont.truetype(FN + 'ebgi.ttf', s)
mono = lambda s: ImageFont.truetype(FN + 'mono500.ttf', s)


def palavras(frase):
    out, dest = [], False
    for i, parte in enumerate(frase.split('*')):
        for w in parte.split():
            out.append((w, dest))
        dest = not dest
    return out


def linhas(d, ws, tam, maxw):
    ls, cur = [], []
    for w, ds in ws:
        teste = cur + [(w, ds)]
        larg = sum(d.textlength(x + ' ', font=(serifi if y else serif)(tam)) for x, y in teste)
        if larg > maxw and cur:
            ls.append(cur); cur = [(w, ds)]
        else:
            cur = teste
    if cur: ls.append(cur)
    return ls


def render(item, outdir):
    im = ImageOps.fit(ImageOps.exif_transpose(Image.open(FOT + item['foto'])).convert('RGB'), (W, H),
                      centering=(item.get('cx', 0.5), item.get('cy', 0.3)))
    y0 = 640
    mask = Image.new('L', (1, H - y0))
    for y in range(H - y0):
        mask.putpixel((0, y), int(245 * min(1, (y / (H - y0)) ** 1.1 * 1.25)))
    im.paste(Image.new('RGB', (W, H - y0), (6, 6, 6)), (0, y0), mask.resize((W, H - y0)))
    d = ImageDraw.Draw(im)
    tam = item.get('tam', 64)
    ws = palavras(item['frase'])
    ls = linhas(d, ws, tam, 900)
    while len(ls) > 4 and tam > 46:
        tam -= 4; ls = linhas(d, ws, tam, 900)
    lh = int(tam * 1.18)
    y = 1235 - lh * len(ls)
    for l in ls:
        x = 90
        for w, ds in l:
            f = (serifi if ds else serif)(tam)
            d.text((x, y), w, font=f, fill=LM if ds else (245, 245, 240), stroke_width=2, stroke_fill=(0, 0, 0))
            x += d.textlength(w + ' ', font=f)
        y += lh
    d.text((90, 1272), '@o.ighormiranda', font=mono(22), fill=(200, 200, 200))
    out = os.path.join(outdir, item['id'] + '.jpg')
    im.save(out, quality=92)
    return out


if __name__ == '__main__':
    lista = json.load(open(sys.argv[1])); outdir = sys.argv[2]; os.makedirs(outdir, exist_ok=True)
    for it in lista:
        print(render(it, outdir))
