# -*- coding: utf-8 -*-
"""Renderiza os carrosseis de janeiro/2027. Uso: python3 gerar.py [j01 j02 ...]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conteudo import POSTS

D = os.path.dirname(os.path.abspath(__file__))
FD = '/home/claude/posts-instagram/ferramentas/fonts/'
FOT = '/home/claude/posts-instagram/fotos/'
HER = '/mnt/project-files/personagens-liga/'
OUT = os.path.join(D, 'artes')
W, H, M = 1080, 1350, 90

PR = (12, 12, 12); BR = (250, 250, 246); CR = (242, 237, 226); LM = (154, 224, 76)
VD = (28, 120, 44); VE = (10, 38, 22); RED = (212, 62, 50); CZ = (150, 150, 150)
CZE = (70, 70, 70); GRID = (26, 26, 26)

_fc = {}
def f(n, s):
    k = (n, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + n + '.ttf', s)
    return _fc[k]

def segs_line(ln):
    out, dest = [], False
    for part in ln.split('*'):
        if part: out.append((part, dest))
        dest = not dest
    return out

def wrap(d, txt, ft, maxw):
    """quebra mantendo os marcadores *; devolve linhas com estado de destaque preservado"""
    lines = []
    dest = False
    for para in txt.split('\n'):
        words = para.split(' ')
        cur = ''; cur_plain = ''
        start_dest = dest
        for w in words:
            plain = w.replace('*', '')
            t = (cur_plain + ' ' + plain).strip()
            if d.textlength(t, font=ft) > maxw and cur:
                lines.append((cur, start_dest))
                start_dest = dest
                cur, cur_plain = w, plain
            else:
                cur = (cur + ' ' + w).strip(); cur_plain = t
            dest = dest ^ (w.count('*') % 2 == 1)
        lines.append((cur, start_dest))
    return lines

def draw_rich(d, txt, x, y, size, font, cor, dcor, maxw=W - 2 * M, lh=1.16, align='l', sombra=None):
    ft = f(font, size)
    for ln, sd in wrap(d, txt, ft, maxw):
        dest = sd; xx = x
        if align == 'c':
            xx = x + (maxw - d.textlength(ln.replace('*', ''), font=ft)) / 2
        parts = ln.split('*')
        for i, part in enumerate(parts):
            if part:
                if sombra: d.text((xx + 3, y + 3), part, font=ft, fill=sombra)
                d.text((xx, y), part, font=ft, fill=dcor if dest else cor)
                xx += d.textlength(part, font=ft)
            if i < len(parts) - 1: dest = not dest
        y += int(size * lh)
    return y

def fit(d, txt, font, size, maxw, maxh, lh=1.16, minsize=30):
    while size > minsize:
        n = len(wrap(d, txt, f(font, size), maxw))
        if n * size * lh <= maxh: break
        size -= 2
    return size

def rodape(d, n, tot, cor):
    ft = f('mono500', 24)
    d.text((M, H - 92), '@o.ighormiranda', font=ft, fill=cor)
    p = f'{n:02d}/{tot:02d}'
    d.text((W - M - d.textlength(p, font=ft), H - 92), p, font=ft, fill=cor)

def arrasta(d, x, y, cor, fundo=None):
    ft = f('mono500', 30); t = 'arrasta'
    w = d.textlength(t, font=ft)
    if fundo: d.rounded_rectangle((x - 18, y - 12, x + w + 58, y + 44), 26, fill=fundo)
    d.text((x, y), t, font=ft, fill=cor)
    xx = x + w + 14; d.polygon([(xx, y + 6), (xx, y + 32), (xx + 22, y + 19)], fill=cor)

def chip(d, x, y, txt, bg, fg, size=26):
    ft = f('mono500', size); w = d.textlength(txt, font=ft)
    d.rounded_rectangle((x, y, x + w + 40, y + size + 26), 10, fill=bg)
    d.text((x + 20, y + 11), txt, font=ft, fill=fg)
    return y + size + 26

def tracked(d, x, y, txt, ft, cor, tr=4):
    for c in txt:
        d.text((x, y), c, font=ft, fill=cor); x += d.textlength(c, font=ft) + tr

def foto_cheia(path, oy=0.0):
    im = ImageOps.exif_transpose(Image.open(FOT + path)).convert('RGB')
    r = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    x = (im.width - W) // 2; y = int((im.height - H) * oy)
    return im.crop((x, y, x + W, y + H))

def gradiente(im, start, cor=(0, 0, 0), maxa=235):
    g = Image.new('L', (1, H))
    for yy in range(H):
        a = 0 if yy < start else int(maxa * min(1, (yy - start) / (H - start) * 1.5) ** 1.1)
        g.putpixel((0, yy), a)
    g = g.resize((W, H)); camada = Image.new('RGB', (W, H), cor)
    return Image.composite(camada, im, g)

# ---------------------------------------------------------------- genericos
def tela_texto(s, n, tot, bg, cor, dcor, sub_cor, font='pjs800', y0=None):
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    size = fit(d, s['titulo'], font, s.get('tam', 72), W - 2 * M, 520)
    th = len(wrap(d, s['titulo'], f(font, size), W - 2 * M)) * size * 1.16
    subh = 0
    if s.get('sub'):
        subh = 40 + len(wrap(d, s['sub'], f('pjs500', 40), W - 2 * M)) * 40 * 1.35
    y = y0 if y0 else int((H - th - subh) / 2) - 20
    if s.get('chapeu'):
        tracked(d, M, y - 70, s['chapeu'].upper(), f('mono500', 28), dcor)
    y = draw_rich(d, s['titulo'], M, y, size, font, cor, dcor)
    if s.get('sub'): draw_rich(d, s['sub'], M, y + 40, 40, 'pjs500', sub_cor, dcor, lh=1.35)
    rodape(d, n, tot, sub_cor)
    return im

def tela_lista(s, n, tot, bg, cor, dcor, sub_cor, marca='num'):
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    y = 250
    if s.get('chapeu'): tracked(d, M, y - 70, s['chapeu'].upper(), f('mono500', 28), dcor)
    y = draw_rich(d, s['titulo'], M, y, 70, 'pjs800', cor, dcor) + 50
    k = len(s['itens']); size = 46 if k <= 3 else 42
    for i, it in enumerate(s['itens']):
        if marca == 'num':
            d.text((M, y - 6), f'{i+1:02d}', font=f('Anton-Regular', 66), fill=dcor)
        else:
            d.rounded_rectangle((M, y + 4, M + 52, y + 56), 10, outline=dcor, width=5)
        y = draw_rich(d, it, M + 120, y, size, 'pjs700', cor, dcor, maxw=W - 2 * M - 120, lh=1.22) + 44
    rodape(d, n, tot, sub_cor)
    return im

# ---------------------------------------------------------------- moldes
def m_N(p, s, n, tot):
    if s['t'] == 'capa':
        im = Image.new('RGB', (W, H), PR); d = ImageDraw.Draw(im)
        ft = f('Anton-Regular', 430)
        d.text((W / 2 - d.textlength('2027', font=ft) / 2, 90), '2027', font=ft, fill=VD)
        tracked(d, M, 640, s['chapeu'].upper(), f('mono500', 30), LM)
        y = draw_rich(d, s['titulo'], M, 700, 84, 'pjs800', BR, LM)
        draw_rich(d, s['sub'], M, y + 30, 38, 'pjs500', (200, 200, 200), LM, lh=1.3)
        arrasta(d, M, H - 170, PR, LM); rodape(d, n, tot, CZ); return im
    if s['t'] == 'grade':
        im = Image.new('RGB', (W, H), CR); d = ImageDraw.Draw(im)
        draw_rich(d, s['titulo'], M, 110, 64, 'pjs800', PR, VD)
        cw, ch, gx, gy = 290, 238, 15, 15; x0 = (W - 3 * cw - 2 * gx) // 2; y0 = 230
        for i, (mes, txt) in enumerate(s['meses']):
            cx = x0 + (i % 3) * (cw + gx); cy = y0 + (i // 3) * (ch + gy)
            d.rounded_rectangle((cx, cy, cx + cw, cy + ch), 18, fill=BR if i else LM)
            d.text((cx + 22, cy + 16), mes, font=f('Anton-Regular', 50), fill=VD if i else PR)
            draw_rich(d, txt, cx + 22, cy + 88, 27, 'pjs700', PR, PR, maxw=cw - 40, lh=1.2)
        rodape(d, n, tot, CZE); return im
    if s['t'] == 'final': return final_padrao(s, n, tot, PR, BR, LM, CZ)
    return tela_texto(s, n, tot, PR if n % 2 else CR, BR if n % 2 else PR, LM if n % 2 else VD, CZ if n % 2 else CZE)

def final_padrao(s, n, tot, bg, cor, dcor, sub_cor, botao=True):
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    y = draw_rich(d, s['titulo'], M, 380, 80, 'pjs800', cor, dcor)
    if s.get('sub'): y = draw_rich(d, s['sub'], M, y + 30, 42, 'pjs500', sub_cor, dcor, lh=1.3)
    if botao:
        d.rounded_rectangle((M, y + 70, M + 560, y + 170), 50, fill=dcor)
        t = 'Seguir @o.ighormiranda'; ft = f('pjs800', 36)
        d.text((M + 280 - d.textlength(t, font=ft) / 2, y + 97), t, font=ft, fill=bg if bg != BR else PR)
    rodape(d, n, tot, sub_cor); return im

def m_G(p, s, n, tot):
    if s['t'] == 'capa':
        im = gradiente(foto_cheia(p['foto'], p.get('oy', 0.25)), 620)
        d = ImageDraw.Draw(im)
        size = fit(d, s['titulo'], 'Poppins-SemiBold', 80, W - 2 * M, 380)
        th = len(wrap(d, s['titulo'], f('Poppins-SemiBold', size), W - 2 * M)) * size * 1.12
        y = int(H - 200 - th)
        tracked(d, M, y - 60, s['chapeu'].upper(), f('mono500', 28), LM)
        draw_rich(d, s['titulo'], M, y, size, 'Poppins-SemiBold', BR, LM, lh=1.12, sombra=(0, 0, 0))
        arrasta(d, W - M - 190, H - 98, LM); d.text((M, H - 92), '@o.ighormiranda', font=f('mono500', 24), fill=(210, 210, 210))
        return im
    if s['t'] == 'num':
        im = Image.new('RGB', (W, H), CR); d = ImageDraw.Draw(im)
        d.text((M - 6, 180), f"{s['k']:02d}", font=f('Anton-Regular', 300), fill=VD)
        y = draw_rich(d, s['titulo'], M, 620, 86, 'ebg', PR, VD, lh=1.1)
        draw_rich(d, s['sub'], M, y + 30, 44, 'pjs500', CZE, VD, lh=1.35)
        rodape(d, n, tot, CZE); return im
    if s['t'] == 'lista': return tela_lista(s, n, tot, PR, BR, LM, CZ)
    if s['t'] == 'final':
        im = gradiente(foto_cheia(p['foto'], p.get('oy', 0.25)).filter(ImageFilter.GaussianBlur(3)), 0, maxa=200)
        d = ImageDraw.Draw(im)
        y = draw_rich(d, s['titulo'], M, 420, 78, 'Poppins-SemiBold', BR, LM, sombra=(0, 0, 0))
        y = draw_rich(d, s['sub'], M, y + 30, 42, 'pjs500', (225, 225, 225), LM, lh=1.3)
        d.rounded_rectangle((M, y + 60, M + 560, y + 160), 50, fill=LM)
        t = 'Seguir @o.ighormiranda'; ft = f('pjs800', 36)
        d.text((M + 280 - d.textlength(t, font=ft) / 2, y + 87), t, font=ft, fill=PR)
        rodape(d, n, tot, (220, 220, 220)); return im
    # texto editorial em serifa
    im = Image.new('RGB', (W, H), CR); d = ImageDraw.Draw(im)
    size = fit(d, s['titulo'], 'ebg', 92, W - 2 * M, 560, lh=1.1)
    th = len(wrap(d, s['titulo'], f('ebg', size), W - 2 * M)) * size * 1.1
    sh = (40 + len(wrap(d, s['sub'], f('pjs500', 42), W - 2 * M)) * 42 * 1.35) if s.get('sub') else 0
    y = int((H - th - sh) / 2)
    if s.get('chapeu'): tracked(d, M, y - 70, s['chapeu'].upper(), f('mono500', 28), VD)
    y = draw_rich(d, s['titulo'], M, y, size, 'ebg', PR, VD, lh=1.1)
    if s.get('sub'): draw_rich(d, s['sub'], M, y + 40, 42, 'pjs500', CZE, VD, lh=1.35)
    rodape(d, n, tot, CZE); return im

def m_J(p, s, n, tot):
    if s['t'] == 'capa':
        im = Image.new('RGB', (W, H), PR); d = ImageDraw.Draw(im)
        ft = f('Anton-Regular', 560); d.text((M - 10, 40), '5', font=ft, fill=RED)
        xx = 420; d.line((xx, 250, xx + 260, 510), fill=BR, width=30); d.line((xx + 260, 250, xx, 510), fill=BR, width=30)
        draw_rich(d, s['titulo'], M, 700, 82, 'pjs800', BR, RED)
        arrasta(d, M, H - 170, BR); rodape(d, n, tot, CZ); return im
    if s['t'] == 'erro':
        im = Image.new('RGB', (W, H), PR); d = ImageDraw.Draw(im)
        d.ellipse((M, 230, M + 150, 380), fill=RED)
        d.line((M + 45, 275, M + 105, 335), fill=BR, width=14); d.line((M + 105, 275, M + 45, 335), fill=BR, width=14)
        tracked(d, M + 190, 280, f"ERRO {s['k']}", f('mono500', 34), RED)
        y = draw_rich(d, s['titulo'], M, 480, 84, 'pjs800', BR, RED)
        d.line((M, y + 30, M + 120, y + 30), fill=RED, width=6)
        draw_rich(d, s['corpo'], M, y + 80, 46, 'pjs500', (205, 205, 205), LM, lh=1.35)
        rodape(d, n, tot, CZ); return im
    return final_padrao(s, n, tot, RED, BR, PR, (255, 225, 220))

def m_A(p, s, n, tot):
    im = Image.new('RGB', (W, H), (18, 18, 18)); d = ImageDraw.Draw(im)
    for x in range(0, W, 54): d.line((x, 0, x, H), fill=GRID)
    for y in range(0, H, 54): d.line((0, y, W, y), fill=GRID)
    ft = f('mono500', 30)
    d.text((80, 70), f"CASO ARQUIVADO · {p['caso']}", font=ft, fill=LM)
    t = '@o.ighormiranda'; d.text((W - 80 - d.textlength(t, font=ft), 70), t, font=ft, fill=CZ)
    pg = f'{n}/{tot}'; d.text((W - 80 - d.textlength(pg, font=ft), H - 100), pg, font=ft, fill=CZ)
    T = lambda txt, y, size=66, cor=BR, font='Poppins-SemiBold': draw_rich(d, txt, 80, y, size, font, cor, LM, maxw=920, lh=1.18)
    t_ = s['t']
    if t_ == 'capa':
        # pasta de arquivo
        d.rounded_rectangle((80, 230, 1000, 900), 18, fill=(214, 196, 150))
        d.rounded_rectangle((80, 200, 420, 260), 14, fill=(214, 196, 150))
        d.rectangle((80, 250, 1000, 900), fill=(224, 208, 166))
        fe = f('Anton-Regular', 170); emp = p['empresa']
        sz = 170
        while d.textlength(emp, font=f('Anton-Regular', sz)) > 820: sz -= 6
        d.text((120, 300), emp, font=f('Anton-Regular', sz), fill=(30, 26, 20))
        d.text((124, 300 + sz + 30), f"caso nº {p['caso']}   ·   status: encerrado", font=f('mono500', 30), fill=(90, 80, 60))
        carimbo(im, 'ARQUIVADO', (430, 640), -9, RED)
        T(p_gancho(s), 960, 60)
        d2 = ImageDraw.Draw(im); arrasta(d2, 80, H - 105, LM)
        return im
    if t_ == 'ficha':
        y = 260
        for a, b in s['ficha']:
            d.text((80, y), a, font=f('mono500', 36), fill=CZ); d.text((360, y), b, font=f('mono500', 36), fill=BR); y += 58
        T(s['texto'], y + 90, 64); return im
    if t_ == 'texto':
        y = T(s['texto'], 320, 76)
        if s.get('sub'): T(s['sub'], y + 50, 50, CZ, 'Poppins-Medium')
        return im
    if t_ == 'ano':
        d.text((80, 260), s['ano'], font=f('Anton-Regular', 300), fill=LM)
        T(s['texto'], 680, 58); return im
    if t_ == 'licao':
        y = T(s['antes'], 320, 74, CZ); T(s['texto'], y + 50, 84); return im
    if t_ == 'negado':
        carimbo(im, 'NEGADO', (150, 360), -8, LM); T(s['texto'], 700, 96); return im
    if t_ == 'salva':
        d.text((80, 240), 'SALVA ESTE', font=f('mono500', 36), fill=LM)
        y = T(s['titulo'], 300, 66)
        for i, q in enumerate(s['itens']):
            d.text((80, y + 48), f'0{i+1}', font=f('Anton-Regular', 70), fill=LM)
            y = draw_rich(d, q, 190, y + 58, 50, 'Poppins-SemiBold', BR, LM, maxw=800, lh=1.18)
        return im
    if t_ == 'final':
        y = T(s['texto'], 380, 92)
        d.rounded_rectangle((80, y + 70, 700, y + 170), 20, fill=LM)
        d.text((115, y + 88), 'Segue o perfil', font=f('pjs800', 56), fill=(10, 10, 10))
        T(s['sub'], y + 250, 48, CZ); return im

def p_gancho(s): return s['gancho']

def carimbo(im, txt, xy, ang, cor):
    ft = f('Anton-Regular', 96); tmp = Image.new('RGBA', (1000, 220), (0, 0, 0, 0)); td = ImageDraw.Draw(tmp)
    w = td.textlength(txt, font=ft); td.rectangle((10, 10, w + 60, 180), outline=cor, width=9); td.text((35, 28), txt, font=ft, fill=cor)
    tmp = tmp.rotate(ang, expand=True, resample=Image.BICUBIC); im.paste(tmp, xy, tmp)

def janela(d, x, y, w, h, bg=BR):
    d.rounded_rectangle((x, y, x + w, y + h), 28, fill=bg)
    d.rounded_rectangle((x, y, x + w, y + 70), 28, fill=(225, 222, 214)); d.rectangle((x, y + 40, x + w, y + 70), fill=(225, 222, 214))
    for i, c in enumerate([(232, 92, 80), (240, 190, 70), (110, 196, 90)]):
        d.ellipse((x + 30 + i * 40, y + 24, x + 52 + i * 40, y + 46), fill=c)

def m_B(p, s, n, tot):
    im = Image.new('RGB', (W, H), CR); d = ImageDraw.Draw(im)
    if s['t'] == 'capa':
        chip(d, M, 150, 'PEDIDO PRONTO PRA IA', PR, LM)
        y = draw_rich(d, s['titulo'], M, 250, fit(d, s['titulo'], 'pjs800', 78, W - 2 * M, 420), 'pjs800', PR, VD)
        draw_rich(d, s['sub'], M, y + 24, 38, 'pjs500', CZE, VD, lh=1.3)
        janela(d, M, 860, W - 2 * M, 300)
        fb = f('pjs700', 38); ls = [l for l, _ in wrap(d, s['bolha'], fb, 640)]
        bw = max(d.textlength(l, font=fb) for l in ls) + 60; bh = len(ls) * 50 + 40
        d.rounded_rectangle((W - M - 40 - bw, 960, W - M - 40, 960 + bh), 36, fill=VD)
        for i, l in enumerate(ls): d.text((W - M - 10 - bw, 980 + i * 50), l, font=fb, fill=BR)
        arrasta(d, M, H - 100, PR); return im
    if s['t'] == 'prompt':
        tracked(d, M, 150, s['titulo'].upper(), f('mono500', 30), VD)
        ft = f('mono500', 36); lines = wrap(d, s['prompt'], ft, W - 2 * M - 100)
        size = 36
        while len(lines) * size * 1.5 > 820 and size > 26:
            size -= 2; ft = f('mono500', size); lines = wrap(d, s['prompt'], ft, W - 2 * M - 100)
        h = int(len(lines) * size * 1.5) + 140
        janela(d, M, 220, W - 2 * M, h)
        y = 320
        for ln, _ in lines:
            xx = M + 50
            for part in ln.replace('*', '').split('['):
                if ']' in part:
                    a, b = part.split(']', 1)
                    seg = '[' + a + ']'; d.text((xx, y), seg, font=ft, fill=VD); xx += d.textlength(seg, font=ft)
                    d.text((xx, y), b, font=ft, fill=PR); xx += d.textlength(b, font=ft)
                else:
                    d.text((xx, y), part, font=ft, fill=PR); xx += d.textlength(part, font=ft)
            y += int(size * 1.5)
        chip(d, M, 220 + h + 40, 'troque o que está entre [ ]', VD, BR, 24)
        rodape(d, n, tot, CZE); return im
    if s['t'] == 'lista': return tela_lista(s, n, tot, CR, PR, VD, CZE, 'check')
    if s['t'] == 'final': return final_padrao(s, n, tot, VD, BR, LM, (215, 240, 215))
    return tela_texto(s, n, tot, CR, PR, VD, CZE)

def m_D(p, s, n, tot):
    if s['t'] == 'capa':
        im = Image.new('RGB', (W, H), PR); d = ImageDraw.Draw(im)
        d.rectangle((0, H // 2, W, H), fill=LM)
        d.text((M, 90), 'MITO', font=f('Anton-Regular', 150), fill=(90, 90, 90))
        d.line((M - 10, 190, M + 300, 190), fill=RED, width=14)
        d.text((M, H - 380), 'VERDADE', font=f('Anton-Regular', 200), fill=VD)
        draw_rich(d, s['titulo'], M, 320, fit(d, s['titulo'], 'pjs800', 76, W - 2 * M, 300, lh=1.1), 'pjs800', BR, LM, lh=1.1)
        arrasta(d, M, H // 2 + 60, PR); return im
    if s['t'] == 'mito':
        im = Image.new('RGB', (W, H), PR); d = ImageDraw.Draw(im)
        d.rectangle((0, 640, W, H), fill=LM)
        chip(d, M, 140, 'MITO', RED, BR, 30)
        ft = f('pjs800', 64); y = 250
        for ln, _ in wrap(d, s['mito'], ft, W - 2 * M):
            d.text((M, y), ln, font=ft, fill=(190, 190, 190))
            w = d.textlength(ln, font=ft); d.line((M, y + 40, M + w, y + 40), fill=RED, width=7); y += 76
        chip(d, M, 700, 'VERDADE', PR, LM, 30)
        draw_rich(d, s['verdade'], M, 810, 58, 'pjs800', PR, PR, lh=1.2)
        rodape(d, n, tot, (40, 70, 20)); return im
    if s['t'] == 'final': return final_padrao(s, n, tot, LM, PR, VD, (40, 70, 20))
    return tela_texto(s, n, tot, PR, BR, LM, CZ)

def m_E(p, s, n, tot):
    if s['t'] == 'capa':
        im = Image.new('RGB', (W, H), BR); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, W // 2, H), fill=(228, 226, 220)); d.rectangle((W // 2, 0, W, H), fill=LM)
        d.text((M, 120), 'ANTES', font=f('Anton-Regular', 110), fill=(150, 150, 146))
        t = 'DEPOIS'; d.text((W - M - d.textlength(t, font=f('Anton-Regular', 110)), 120), t, font=f('Anton-Regular', 110), fill=PR)
        d.rounded_rectangle((M - 20, 520, W - M + 20, 1010), 30, fill=PR)
        draw_rich(d, s['titulo'], M + 30, 570, fit(d, s['titulo'], 'pjs800', 76, W - 2 * M - 60, 400), 'pjs800', BR, LM, maxw=W - 2 * M - 60)
        arrasta(d, M, H - 110, PR); return im
    if s['t'] == 'ad':
        im = Image.new('RGB', (W, H), BR); d = ImageDraw.Draw(im)
        tracked(d, M, 120, s['chapeu'].upper(), f('mono500', 28), VD)
        d.rounded_rectangle((M, 190, W - M, 520), 26, fill=(238, 236, 230))
        chip(d, M + 40, 220, 'ANTES', (170, 170, 165), BR, 24)
        draw_rich(d, s['antes'], M + 40, 310, 46, 'pjs500', (130, 130, 126), VD, maxw=W - 2 * M - 80, lh=1.3)
        d.polygon([(W // 2 - 40, 545), (W // 2 + 40, 545), (W // 2, 600)], fill=VD)
        d.rounded_rectangle((M, 625, W - M, 1190), 26, fill=BR, outline=VD, width=6)
        chip(d, M + 40, 655, 'DEPOIS', VD, BR, 24)
        sz = fit(d, s['depois'], 'pjs700', 50, W - 2 * M - 80, 400, lh=1.3)
        draw_rich(d, s['depois'], M + 40, 745, sz, 'pjs700', PR, VD, maxw=W - 2 * M - 80, lh=1.3)
        rodape(d, n, tot, CZE); return im
    if s['t'] == 'lista': return tela_lista(s, n, tot, LM, PR, VD, (40, 70, 20))
    if s['t'] == 'final': return final_padrao(s, n, tot, PR, BR, LM, CZ)
    return tela_texto(s, n, tot, BR, PR, VD, CZE)

def heroi_img(p):
    return Image.open(HER + p['arte']).convert('RGB')

def m_F(p, s, n, tot):
    NAVY = (14, 16, 26)
    if s['t'] == 'capa':
        h = heroi_img(p); art = ImageOps.fit(h, (W, 960), centering=(0.5, p.get('cy', 0.55)))
        im = Image.new('RGB', (W, H), NAVY); im.paste(art, (0, 0))
        g = Image.new('L', (1, 200)); [g.putpixel((0, i), int(255 * i / 199)) for i in range(200)]
        im.paste(Image.new('RGB', (W, 200), NAVY), (0, 760), g.resize((W, 200)))
        d = ImageDraw.Draw(im)
        tracked(d, M, 930, s['chapeu'].upper(), f('mono500', 28), LM)
        draw_rich(d, s['titulo'], M, 990, fit(d, s['titulo'], 'pjs800', 80, W - 2 * M, 230), 'pjs800', BR, LM, sombra=(0, 0, 0))
        arrasta(d, W - M - 190, 80, LM, (0, 0, 0)); d.text((M, 86), '@o.ighormiranda', font=f('mono500', 24), fill=(230, 230, 230))
        return im
    if s['t'] == 'explica':
        im = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(im)
        h = heroi_img(p); h = ImageOps.fit(h, (360, 360), centering=(0.5, 0.18))
        mask = Image.new('L', (360, 360), 0); ImageDraw.Draw(mask).ellipse((0, 0, 360, 360), fill=255)
        im.paste(h, (M, 170), mask); d.ellipse((M - 6, 164, M + 366, 536), outline=LM, width=6)
        y = draw_rich(d, 'Os superagentes são *personagens.*', M, 620, 70, 'pjs800', BR, LM)
        draw_rich(d, 'Cada um representa uma etapa do trabalho aqui na Liga. Por trás de cada um tem IA, regra e gente revisando.', M, y + 30, 44, 'pjs500', (200, 204, 215), LM, lh=1.35)
        rodape(d, n, tot, (140, 145, 160)); return im
    if s['t'] == 'lista': return tela_lista(s, n, tot, LM, PR, VD, (40, 70, 20))
    if s['t'] == 'check':
        return tela_lista(dict(s, titulo=s['chapeu'], chapeu=None), n, tot, LM, PR, VD, (40, 70, 20), 'check')
    if s['t'] == 'final': return final_padrao(s, n, tot, NAVY, BR, LM, (140, 145, 160))
    im = tela_texto(s, n, tot, NAVY, BR, LM, (170, 175, 190))
    return im

def m_C(p, s, n, tot):
    if s['t'] == 'capa':
        im = Image.new('RGB', (W, H), LM); d = ImageDraw.Draw(im)
        for i in range(3):
            y = 170 + i * 110
            d.rounded_rectangle((M, y, M + 70, y + 70), 14, fill=PR)
            d.line((M + 16, y + 36, M + 30, y + 52, M + 56, y + 18), fill=LM, width=10)
            d.rounded_rectangle((M + 100, y + 24, M + 100 + [520, 420, 600][i], y + 46), 11, fill=(120, 190, 60))
        tracked(d, M, 560, 'CHECKLIST · SALVA', f('mono500', 30), VE)
        y = draw_rich(d, s['titulo'], M, 620, fit(d, s['titulo'], 'pjs800', 84, W - 2 * M, 380), 'pjs800', PR, VE)
        draw_rich(d, s['sub'], M, y + 30, 40, 'pjs500', (30, 60, 20), VE, lh=1.3)
        arrasta(d, M, H - 120, LM, PR); return im
    if s['t'] == 'check':
        im = Image.new('RGB', (W, H), BR); d = ImageDraw.Draw(im)
        tracked(d, M, 170, s['chapeu'].upper(), f('mono500', 30), VD)
        y = 270; k = len(s['itens']); size = 52 if k <= 3 else 46; gap = 70 if k <= 3 else 50
        for it in s['itens']:
            d.rounded_rectangle((M, y + 2, M + 64, y + 66), 14, outline=VD, width=6)
            y = draw_rich(d, it, M + 110, y, size, 'pjs700', PR, VD, maxw=W - 2 * M - 110, lh=1.22) + gap
            d.line((M, y - gap // 2, W - M, y - gap // 2), fill=(230, 230, 225), width=2)
        rodape(d, n, tot, CZE); return im
    if s['t'] == 'final': return final_padrao(s, n, tot, PR, BR, LM, CZ)
    return tela_texto(s, n, tot, VE, BR, LM, (170, 200, 170))

CHATBG = (236, 229, 218)
def bolha(d, txt, lado, y, riscado=False, size=48):
    ft = f('pjs500', size); maxw = 780
    lines = [l for l, _ in wrap(d, txt, ft, maxw - 60)]
    w = max(d.textlength(l, font=ft) for l in lines) + 60; h = len(lines) * int(size * 1.35) + 44
    x = M if lado == 'c' else W - M - w
    d.rounded_rectangle((x, y, x + w, y + h), 30, fill=BR if lado == 'c' else (214, 246, 196))
    yy = y + 22
    for l in lines:
        d.text((x + 30, yy), l, font=ft, fill=(140, 140, 140) if riscado else PR)
        if riscado:
            lw = d.textlength(l, font=ft); d.line((x + 30, yy + size * 0.6, x + 30 + lw, yy + size * 0.6), fill=RED, width=5)
        yy += int(size * 1.35)
    return y + h + 26

def m_I(p, s, n, tot):
    if s['t'] in ('capa', 'chat'):
        im = Image.new('RGB', (W, H), CHATBG); d = ImageDraw.Draw(im)
        for yy in range(0, H, 60):
            for xx in range(30 * ((yy // 60) % 2), W, 60): d.ellipse((xx, yy, xx + 6, yy + 6), fill=(226, 218, 205))
        if s['t'] == 'capa':
            d.rectangle((0, 0, W, 150), fill=VE)
            d.ellipse((M, 40, M + 70, 110), fill=(120, 140, 125)); d.text((M + 95, 50), 'Cliente', font=f('pjs700', 38), fill=BR)
            d.text((M + 95, 96), 'online', font=f('pjs500', 24), fill=(180, 210, 190))
            et='EXEMPLO CRIADO'; fe=f('mono500', 24); d.text((W - M - d.textlength(et, font=fe), 62), et, font=fe, fill=(180, 210, 190))
            y = 220
            for lado, t in s['chat']: y = bolha(d, t, lado, y)
            d.text((W - M - d.textlength(s['rodape'], font=f('pjs500', 28)), y - 10), s['rodape'], font=f('pjs500', 28), fill=(120, 120, 115))
            d.rounded_rectangle((M - 20, 720, W - M + 20, 1180), 30, fill=PR)
            draw_rich(d, s['titulo'], M + 30, 770, fit(d, s['titulo'], 'pjs800', 80, W - 2 * M - 60, 340), 'pjs800', BR, LM, maxw=W - 2 * M - 60)
            arrasta(d, M, H - 120, PR); return im
        y = draw_rich(d, s['titulo'], M, 300 if len(s['chat'])<3 else 220, 70, 'pjs800', PR, VD) + 70
        for lado, t in s['chat']: y = bolha(d, t, lado, y, s.get('riscado'))
        if s.get('sub'): draw_rich(d, s['sub'], M, y + 30, 44, 'pjs700', RED if s.get('riscado') else PR, VD, lh=1.3)
        rodape(d, n, tot, CZE); return im
    if s['t'] == 'lista': return tela_lista(s, n, tot, VE, BR, LM, (170, 200, 170))
    if s['t'] == 'final': return final_padrao(s, n, tot, VE, BR, LM, (170, 200, 170))
    return tela_texto(s, n, tot, PR, BR, LM, CZ)

def m_K(p, s, n, tot):
    if s['t'] == 'capa':
        im = Image.new('RGB', (W, H), VE); d = ImageDraw.Draw(im)
        for i in range(6):
            cy = 160 + i * 80; d.ellipse((W - 260, cy, W - 210, cy + 50), fill=LM if i < 3 else (40, 80, 50))
            if i < 5: d.line((W - 235, cy + 50, W - 235, cy + 80), fill=(60, 110, 70), width=4)
        tracked(d, M, 640, 'PASSO A PASSO', f('mono500', 30), LM)
        y = draw_rich(d, s['titulo'], M, 700, fit(d, s['titulo'], 'pjs800', 84, W - 2 * M, 300), 'pjs800', BR, LM)
        draw_rich(d, s['sub'], M, y + 24, 40, 'pjs500', (180, 210, 185), LM, lh=1.3)
        arrasta(d, M, H - 120, VE, LM); return im
    if s['t'] == 'passos':
        im = Image.new('RGB', (W, H), VE); d = ImageDraw.Draw(im)
        y = 170; x = M + 50
        ys = []
        for i, (a, b) in enumerate(s['itens']):
            ys.append(y)
            k = s['de'] + i
            d.ellipse((x - 50, y, x + 50, y + 100), fill=LM)
            t = str(k); ft = f('Anton-Regular', 60); d.text((x - d.textlength(t, font=ft) / 2, y + 12), t, font=ft, fill=VE)
            yy = draw_rich(d, a, x + 90, y + 10, 52, 'pjs800', BR, LM, maxw=W - x - 90 - M, lh=1.15)
            yy = draw_rich(d, b, x + 90, yy + 10, 38, 'pjs500', (185, 215, 190), LM, maxw=W - x - 90 - M, lh=1.3)
            y = max(yy, y + 110) + 70
        im2 = Image.new('RGB', (W, H), VE); d2 = ImageDraw.Draw(im2); d2.line((x, ys[0] + 50, x, ys[-1] + 50), fill=(50, 100, 60), width=6)
        from PIL import ImageChops
        im = ImageChops.lighter(im, im2); d = ImageDraw.Draw(im)
        rodape(d, n, tot, (150, 190, 160)); return im
    if s['t'] == 'chat':
        return m_I(p, s, n, tot)
    if s['t'] == 'final': return final_padrao(s, n, tot, LM, PR, VE, (40, 70, 20))
    return tela_texto(s, n, tot, CR, PR, VD, CZE)

def centraliza(im, bg, top=120, bot=H - 120):
    reg = im.crop((0, top, W, bot)); fundo = Image.new('RGB', reg.size, bg)
    from PIL import ImageChops
    bb = ImageChops.difference(reg, fundo).convert('L').point(lambda v: 255 if v > 30 else 0).getbbox()
    if not bb: return im
    y1, y2 = bb[1], bb[3]; h = y2 - y1; ny = int((bot - top - h) / 2) - 10
    bloco = reg.crop((0, y1, W, y2)); novo = Image.new('RGB', reg.size, bg); novo.paste(bloco, (0, ny))
    im.paste(novo, (0, top)); return im

CENTRO = ('lista', 'check', 'passos', 'num', 'mito_')

MOLDES = dict(N=m_N, G=m_G, J=m_J, A=m_A, B=m_B, D=m_D, E=m_E, F=m_F, C=m_C, I=m_I, K=m_K)

def render(p):
    os.makedirs(OUT, exist_ok=True)
    tot = len(p['slides']); fs = []
    for i, s in enumerate(p['slides']):
        im = MOLDES[p['molde']](p, s, i + 1, tot)
        if s['t'] in CENTRO: im = centraliza(im, im.getpixel((3, 140)))
        fn = os.path.join(OUT, f"{p['id']}_slide{i+1:02d}.jpg"); im.save(fn, quality=90); fs.append(fn)
    return fs

if __name__ == '__main__':
    alvo = sys.argv[1:]
    for p in POSTS:
        if not alvo or p['id'] in alvo:
            render(p); print(p['id'], len(p['slides']))
