"""Carrosséis do @tedtornado (Tornado Tráfego). 1080x1350.
Uso: python3 gerar_lote1.py roteiro.md pasta_saida
Lê o arquivo do lote (seções "## N. título", telas numeradas) e gera N_XX.jpg.
Visual: fundo do logo (#14110F), branco, vermelho do logo, Anton nos títulos, Poppins no texto.
*trecho* sai em vermelho.
"""
import sys, os, re, math
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
FN = os.path.join(BASE, '..', '..', 'ferramentas', 'fonts') + '/'
W, H, M = 1080, 1350, 90
FUNDO, BRANCO, VERM, CINZA = (20, 17, 15), (250, 248, 245), (214, 18, 8), (150, 146, 142)
AMAR, PRETO = (245, 200, 0), (10, 10, 10)
F = lambda n, s: ImageFont.truetype(FN + n, s)
ANTON = lambda s: F('Anton-Regular.ttf', s)
POP = lambda s: F('Poppins-SemiBold.ttf', s)
POPM = lambda s: F('Poppins-Medium.ttf', s)
MONO = lambda s: F('mono500.ttf', s)

SERIES = {1: 'OLHO DO FURACÃO', 9: 'OLHO DO FURACÃO', 3: 'ALERTA DE TORNADO', 4: 'ALERTA DE TORNADO',
          8: 'ALERTA DE TORNADO', 13: 'ALERTA DE TORNADO', 2: 'KIT DE SOBREVIVÊNCIA',
          6: 'KIT DE SOBREVIVÊNCIA', 7: 'KIT DE SOBREVIVÊNCIA', 15: 'ESCALA TORNADO', 16: 'RASTRO DO TORNADO'}
BORDAO = 'Quem aparece todo dia vira tornado. Quem some vira brisa.'

LOGO = Image.open(os.path.join(BASE, 'logo-fundo-preto.png')).convert('RGB')
ICONE = LOGO.crop((320, 220, 770, 680))      # só o funil
MARCA = LOGO.crop((200, 715, 880, 905))      # TORNADO TRAFEGO


def ler(md):
    txt = open(md, encoding='utf-8').read()
    posts = {}
    for bloco in re.split(r'\n## ', txt)[1:]:
        m = re.match(r'(\d+)\. ', bloco)
        if not m:
            continue
        n = int(m.group(1))
        corpo = bloco.split('**Legenda:**')[0]
        telas = [re.sub(r'^\d+\. ', '', l).strip() for l in corpo.splitlines()[1:] if re.match(r'^\d+\. ', l)]
        leg = re.search(r'\*\*Legenda:\*\*\n```\n(.*?)\n```', bloco, re.S)
        posts[n] = {'telas': telas, 'legenda': leg.group(1) if leg else ''}
    return posts


def palavras(t):
    out, dest = [], False
    for parte in t.split('*'):
        for w in parte.split():
            out.append((w, dest))
        dest = not dest
    return out


def linhas(d, t, f, maxw):
    ls, cur = [], []
    for w in palavras(t):
        teste = cur + [w]
        if cur and d.textlength(' '.join(x for x, _ in teste), font=f) > maxw:
            ls.append(cur); cur = [w]
        else:
            cur = teste
    if cur:
        ls.append(cur)
    return ls


def bloco(d, t, f, y, maxw, lh, cor=BRANCO, centro=False):
    for l in linhas(d, t, f, maxw):
        larg = d.textlength(' '.join(x for x, _ in l), font=f)
        x = (W - larg) / 2 if centro else M
        for w, dest in l:
            d.text((x, y), w, font=f, fill=VERM if dest else cor)
            x += d.textlength(w + ' ', font=f)
        y += lh
    return y


def altura(d, t, f, maxw, lh):
    return len(linhas(d, t, f, maxw)) * lh


def espiral(im, forte=False):
    """anéis elípticos de vento no canto direito, discretos"""
    camada = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    cx, cy = W - 120, 260
    for i in range(9):
        rx, ry = 420 - i * 38, 90 - i * 8
        y = cy + i * 62
        a = (60 if forte else 34) if i % 3 else (90 if forte else 55)
        cor = (214, 18, 8, a) if i % 3 == 1 else (255, 255, 255, a // 2)
        d.ellipse((cx - rx - i * 10, y - ry, cx + rx - i * 10, y + ry), outline=cor, width=6)
    im.paste(camada, (0, 0), camada)


def selo(d, serie, y=M):
    if not serie:
        return
    f = MONO(26)
    larg = d.textlength(serie, font=f) + 44
    d.rounded_rectangle((M, y, M + larg, y + 52), radius=26, fill=VERM)
    d.text((M + 22, y + 11), serie, font=f, fill=BRANCO)


def faixa_alerta(im):
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 40), fill=AMAR)
    for x in range(-60, W + 60, 70):
        d.polygon([(x, 40), (x + 35, 40), (x + 75, 0), (x + 40, 0)], fill=PRETO)


def rodape(im, i, n):
    d = ImageDraw.Draw(im)
    ic = ICONE.resize((54, 55))
    im.paste(ic, (M, H - 112))
    d.text((M + 66, H - 100), '@tedtornado', font=MONO(24), fill=CINZA)
    t = f'{i:02d}/{n:02d}'
    d.text((W - M - d.textlength(t, font=MONO(24)), H - 100), t, font=MONO(24), fill=CINZA)


def capa(t, serie, n_total, alerta):
    im = Image.new('RGB', (W, H), FUNDO)
    espiral(im, forte=True)
    if alerta:
        faixa_alerta(im)
    d = ImageDraw.Draw(im)
    selo(d, serie, y=M + (30 if alerta else 0))
    tam = 118
    while altura(d, t, ANTON(tam), W - 2 * M, int(tam * 1.12)) > 760 and tam > 70:
        tam -= 6
    lh = int(tam * 1.12)
    h = altura(d, t, ANTON(tam), W - 2 * M, lh)
    y = 1130 - h
    d.rectangle((M, y - 40, M + 140, y - 28), fill=VERM)
    bloco(d, t, ANTON(tam), y, W - 2 * M, lh)
    d.text((M, 1205), 'arrasta pro lado  >>', font=MONO(26), fill=CINZA)
    rodape(im, 1, n_total)
    return im


def tela(t, i, n_total, serie):
    im = Image.new('RGB', (W, H), FUNDO)
    espiral(im)
    d = ImageDraw.Draw(im)
    # numeração das listas ("1: ...", "A: ...", "F0: ...") vira destaque vermelho
    m = re.match(r'^((?:\d|[A-D]|F\d)):\s*(.*)$', t)
    chave = None
    if m:
        chave, t = m.group(1), m.group(2)[:1].upper() + m.group(2)[1:]
    curto = len(t) <= 70
    f, lh = (ANTON(92), 104) if curto else (POP(56), 76)
    if not curto and len(t) > 150:
        f, lh = POP(46), 64
    h = altura(d, t, f, W - 2 * M, lh)
    topo = (H - h) / 2 - (60 if chave else 0)
    if chave:
        d.text((M, topo - 170), chave, font=ANTON(150), fill=VERM)
    else:
        d.rectangle((M, topo - 50, M + 90, topo - 40), fill=VERM)
    bloco(d, t, f, topo, W - 2 * M, lh)
    selo(d, serie)
    rodape(im, i, n_total)
    return im


def final(i, n_total):
    im = Image.new('RGB', (W, H), FUNDO)
    d = ImageDraw.Draw(im)
    marca = MARCA.resize((680, 190))
    ic = ICONE.resize((360, 368))
    im.paste(ic, ((W - 360) // 2, 170))
    im.paste(marca, ((W - 680) // 2, 560))
    y = bloco(d, 'Siga *@tedtornado* pra aparecer mais na sua cidade.', POP(52), 830, W - 2 * M, 72, centro=True)
    bloco(d, BORDAO, POPM(36), y + 40, W - 2 * M - 60, 52, cor=CINZA, centro=True)
    rodape(im, i, n_total)
    return im


def gerar(n, post, saida):
    serie = SERIES.get(n)
    telas = post['telas']
    total = len(telas) + 1
    alerta = serie == 'ALERTA DE TORNADO'
    arqs = []
    for i, t in enumerate(telas, 1):
        im = capa(t, serie, total, alerta) if i == 1 else tela(t, i, total, serie)
        p = os.path.join(saida, f'p{n:02d}_{i:02d}.jpg'); im.save(p, quality=92); arqs.append(p)
    p = os.path.join(saida, f'p{n:02d}_{total:02d}.jpg'); final(total, total).save(p, quality=92); arqs.append(p)
    return arqs


if __name__ == '__main__':
    md, saida = sys.argv[1], sys.argv[2]
    os.makedirs(saida, exist_ok=True)
    posts = ler(md)
    so = [int(x) for x in sys.argv[3:]] or [k for k in posts if k != 14]
    for n in so:
        print(n, len(gerar(n, posts[n], saida)))
