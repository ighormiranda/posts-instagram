"""Carrossel CAV3 (Victor Fortunato) no visual do @o.ighormiranda. 1080x1350, 11 slides.
Uso: python3 cav3.py roteiro.json pasta_saida
roteiro.json: {"id": "noel", "telas": [ {"cima": "...", "baixo": "...", "foto_cima": opcional, "foto_baixo": opcional}, x4 ],
  "quebra": {"blocos": ["...", "..."], "foto": opcional},
  "dev": [ {"chapeu": "...", "blocos": ["...", "..."]}, {...} ],
  "cta": {"frase": "...", "palavra": "PRESENÇA", "oferta": "Presença 365"} ou null (vira desenvolvimento),
  "leitura": {"texto": "...", "frase": "..."},
  "opiniao": "...",
  "convite": {"texto": "...", "foto": "pasta/arquivo.jpg"} }
*trecho* sai em destaque (itálico verde na serifa, verde na sans).
Regras de design:
- telas partidas: duas metades de 675 px, linha verde de 6 px no meio, frase em serifa branca no pé de cada metade,
  no máximo 2 linhas; sem foto, a metade vira painel tipográfico (preto em cima, grafite embaixo) com o mesmo pé.
- zona segura: nada abaixo de y=1290 além do rodapé; nada encostado nas bordas (margem 80).
- rodapé discreto: @ à esquerda, NN/11 à direita, mono 22.
"""
import sys, os, json
from PIL import Image, ImageDraw, ImageFont, ImageOps

BASE = os.path.dirname(os.path.abspath(__file__))
FN = os.path.join(BASE, 'fonts') + '/'
FOT = os.path.join(BASE, '..', 'fotos') + '/'
W, H, M = 1080, 1350, 80
PRETO, GRAFITE, OSSO, BRANCO = (6, 6, 6), (22, 24, 22), (244, 241, 234), (248, 248, 244)
LIMA, VERDE, CINZA = (154, 224, 76), (30, 130, 42), (165, 168, 160)
F = lambda n, s: ImageFont.truetype(FN + n + '.ttf', s)
SER, SERI = (lambda s: F('ebg', s)), (lambda s: F('ebgi', s))
SANS, SANSB, MONO = (lambda s: F('pjs500', s)), (lambda s: F('pjs800', s)), (lambda s: F('mono500', s))


def palavras(txt):
    out, dest = [], False
    for parte in txt.split('*'):
        for w in parte.split():
            out.append((w, dest))
        dest = not dest
    return out


def quebra(d, ws, fn, fd, maxw):
    ls, cur = [], []
    for w, ds in ws:
        t = cur + [(w, ds)]
        if sum(d.textlength(x + ' ', font=(fd if y else fn)) for x, y in t) > maxw and cur:
            ls.append(cur); cur = [(w, ds)]
        else:
            cur = t
    if cur: ls.append(cur)
    return ls


def escreve(d, txt, x, y, fn, fd, cor, cord, maxw, lh, centro=False, stroke=0):
    ls = quebra(d, palavras(txt), fn, fd, maxw)
    for l in ls:
        larg = sum(d.textlength(w + ' ', font=(fd if ds else fn)) for w, ds in l)
        xx = (W - larg) / 2 if centro else x
        for w, ds in l:
            f = fd if ds else fn
            d.text((xx, y), w, font=f, fill=cord if ds else cor, stroke_width=stroke, stroke_fill=(0, 0, 0))
            xx += d.textlength(w + ' ', font=f)
        y += lh
    return y, len(ls)


def altura(d, txt, fn, fd, maxw, lh):
    return len(quebra(d, palavras(txt), fn, fd, maxw)) * lh


def rodape(d, n, cor=CINZA):
    f = MONO(22)
    d.text((M, 1296), '@o.ighormiranda', font=f, fill=cor)
    p = f'{n:02d}/11'
    d.text((W - M - d.textlength(p, font=f), 1296), p, font=f, fill=cor)


def foto(p, w, h, cy=0.35):
    return ImageOps.fit(ImageOps.exif_transpose(Image.open(FOT + p)).convert('RGB'), (w, h), centering=(0.5, cy))


def gradiente(im, x0, y0, x1, y1, maxa=235):
    h = y1 - y0
    m = Image.new('L', (1, h))
    for y in range(h):
        m.putpixel((0, y), int(maxa * min(1, (y / h) ** 1.2 * 1.3)))
    im.paste(Image.new('RGB', (x1 - x0, h), PRETO), (x0, y0), m.resize((x1 - x0, h)))


def tela(t, n, out):
    """Metade com foto: frase no pé, sobre gradiente. Metade sem foto: painel tipográfico,
    preto em cima (texto claro) e osso embaixo (texto escuro), frase grande e centralizada."""
    im = Image.new('RGB', (W, H), PRETO); d = ImageDraw.Draw(im)
    h = (H - 6) // 2
    for i, k in enumerate(('cima', 'baixo')):
        y0 = 0 if i == 0 else h + 6
        kf = 'foto_' + k
        tem_foto = bool(t.get(kf))
        if tem_foto:
            im.paste(foto(t[kf], W, h, t.get('cy_' + k, 0.3)), (0, y0))
            gradiente(im, 0, y0 + h - t.get('grad', 330), W, y0 + h, t.get('grad_max', 235))
            cor, cord = BRANCO, LIMA
        else:
            fundo, cor, cord = (PRETO, BRANCO, LIMA) if i == 0 else (OSSO, PRETO, VERDE)
            d.rectangle((0, y0, W, y0 + h), fill=fundo)
        tam = 70 if not tem_foto else 58
        while altura(d, t[k], SER(tam), SERI(tam), W - 2 * M, int(tam * 1.14)) > 3 * int(tam * 1.14) and tam > 44:
            tam -= 2
        lh = int(tam * 1.14)
        hh = altura(d, t[k], SER(tam), SERI(tam), W - 2 * M, lh)
        if tem_foto:
            topo = y0 + h - 60 - (40 if i == 1 else 0) - hh
        else:
            topo = y0 + (h - hh) // 2 - (20 if i == 1 else 0)
        if tem_foto and t.get('faixa'):
            # print de tela claro atrás do texto: faixa preta sólida pra leitura
            d.rectangle((0, topo - 34, W, y0 + h), fill=PRETO)
        escreve(d, t[k], M, topo, SER(tam), SERI(tam), cor, cord, W - 2 * M, lh, centro=True, stroke=2 if tem_foto else 0)
    d.rectangle((0, h, W, h + 6), fill=LIMA)
    if t.get('credito'):
        fc = MONO(18); d.text((W - M - d.textlength(t['credito'], font=fc), 24), t['credito'], font=fc, fill=(235, 235, 235), stroke_width=2, stroke_fill=PRETO)
    rodape(d, n, CINZA)
    im.save(out, quality=92)


def quebra_slide(q, out):
    im = Image.new('RGB', (W, H), OSSO); d = ImageDraw.Draw(im)
    if q.get('foto'):
        im.paste(foto(q['foto'], 420, H, q.get('cy', 0.3)), (W - 420, 0)); maxw = W - 420 - 2 * M + 20
    else:
        d.rectangle((W - 300, 0, W, H), fill=PRETO); maxw = W - 300 - 2 * M + 20
    y = 210
    for i, b in enumerate(q['blocos']):
        fn, fd = (SER(50), SERI(50)) if i == 0 else (SANS(34), SANSB(34))
        y, _ = escreve(d, b, M, y, fn, fd, PRETO, VERDE, maxw, int(fn.size * 1.22))
        y += 50
    rodape(d, 5, (90, 90, 90))
    im.save(out, quality=92)


def dev_slide(s, n, escuro, out):
    bg, cor, dest, sub = (PRETO, BRANCO, LIMA, (200, 200, 195)) if escuro else (OSSO, PRETO, VERDE, (60, 60, 58))
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    y = 230
    if s.get('chapeu'):
        d.text((M, y - 70), s['chapeu'].upper(), font=MONO(26), fill=dest)
    y, _ = escreve(d, s['blocos'][0], M, y, SER(56), SERI(56), cor, dest, W - 2 * M, 66)
    d.rectangle((M, y + 40, M + 90, y + 46), fill=dest)
    yy, _ = escreve(d, s['blocos'][1], M, y + 100, SANS(38), SANSB(38), sub, dest, W - 2 * M, 54)
    for it in s.get('itens', []):  # lista pra salvar: um item por linha
        yy += 0
        yy, _ = escreve(d, it, M, yy + 28, SANS(38), SANSB(38), sub, dest, W - 2 * M, 54)
    rodape(d, n, CINZA if escuro else (90, 90, 90))
    im.save(out, quality=92)


def cta_slide(c, out):
    im = Image.new('RGB', (W, H), LIMA); d = ImageDraw.Draw(im)
    d.text((M, 200), c.get('oferta', '').upper(), font=MONO(28), fill=PRETO)
    y, _ = escreve(d, c['frase'], M, 270, SER(58), SERI(58), PRETO, PRETO, W - 2 * M, 68)
    d.rounded_rectangle((M, y + 80, W - M, y + 330), 28, fill=PRETO)
    d.text((M + 50, y + 120), 'Comenta', font=SANS(40), fill=BRANCO)
    d.text((M + 50, y + 170), c['palavra'], font=SANSB(84), fill=LIMA)
    d.text((M + 50, y + 270), 'que eu te mando o link.', font=SANS(34), fill=BRANCO)
    rodape(d, 8, (30, 60, 20))
    im.save(out, quality=92)


def leitura_slide(l, out):
    im = Image.new('RGB', (W, H), OSSO); d = ImageDraw.Draw(im)
    y, _ = escreve(d, l['texto'], M, 220, SANS(40), SANSB(40), (50, 50, 48), VERDE, W - 2 * M, 58)
    d.rectangle((M, y + 60, M + 90, y + 66), fill=VERDE)
    escreve(d, l['frase'], M, y + 130, SERI(70), SERI(70), PRETO, VERDE, W - 2 * M, 82)
    rodape(d, 9, (90, 90, 90))
    im.save(out, quality=92)


def opiniao_slide(o, out):
    im = Image.new('RGB', (W, H), PRETO); d = ImageDraw.Draw(im)
    hh = altura(d, o, SER(64), SERI(64), W - 2 * M, 76)
    escreve(d, o, M, (H - hh) // 2 - 40, SER(64), SERI(64), BRANCO, LIMA, W - 2 * M, 76)
    rodape(d, 10)
    im.save(out, quality=92)


def convite_slide(c, out):
    im = Image.new('RGB', (W, H), PRETO)
    if c.get('foto'):
        im.paste(foto(c['foto'], W, H, c.get('cy', 0.3)), (0, 0))
        gradiente(im, 0, 520, W, H, 245)
        d = ImageDraw.Draw(im)
        hh = altura(d, c['texto'], SER(54), SERI(54), W - 2 * M, 64)
        y = 1150 - hh
        escreve(d, c['texto'], M, y, SER(54), SERI(54), BRANCO, LIMA, W - 2 * M, 64, stroke=1)
        d.text((M, 1190), 'Segue @o.ighormiranda', font=SANSB(34), fill=LIMA)
    else:
        # sem foto (post que não fala do Ighor): tela tipográfica centralizada
        d = ImageDraw.Draw(im)
        hh = altura(d, c['texto'], SER(66), SERI(66), W - 2 * M, 78)
        y = (H - hh) // 2 - 60
        d.rectangle((M, y - 70, M + 90, y - 64), fill=LIMA)
        escreve(d, c['texto'], M, y, SER(66), SERI(66), BRANCO, LIMA, W - 2 * M, 78)
        d.text((M, y + hh + 50), 'Segue @o.ighormiranda', font=SANSB(40), fill=LIMA)
    rodape(d, 11)
    im.save(out, quality=92)


def render(r, outdir):
    os.makedirs(outdir, exist_ok=True); i = r['id']; p = lambda n: os.path.join(outdir, f'{i}_slide{n:02d}.jpg')
    for k, t in enumerate(r['telas'], 1): tela(t, k, p(k))
    quebra_slide(r['quebra'], p(5))
    dev_slide(r['dev'][0], 6, True, p(6)); dev_slide(r['dev'][1], 7, False, p(7))
    if r.get('cta'): cta_slide(r['cta'], p(8))
    else: dev_slide(r['dev'][2], 8, True, p(8))
    leitura_slide(r['leitura'], p(9)); opiniao_slide(r['opiniao'], p(10)); convite_slide(r['convite'], p(11))
    return [p(n) for n in range(1, 12)]


if __name__ == '__main__':
    rs = json.load(open(sys.argv[1]))
    for r in (rs if isinstance(rs, list) else [rs]):
        print(r['id'], len(render(r, sys.argv[2])))
