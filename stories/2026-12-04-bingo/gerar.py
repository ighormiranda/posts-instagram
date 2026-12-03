"""Story 04/12 09h05: bingo do dono de negócio, rediagramado (pedido do Ighor em 03/12).
Faixas livres do story: nada acima de y=330 nem abaixo de y=1490."""
from PIL import Image, ImageDraw, ImageFont
FN = '/home/claude/posts-instagram/ferramentas/fonts/'
F = lambda n, s: ImageFont.truetype(FN + n + '.ttf', s)
W, H, M = 1080, 1920, 90
LM, BR = (154, 224, 76), (248, 248, 244)
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
for y in range(H):
    t = y / H; d.line([(0, y), (W, y)], fill=(int(22 - 18 * t), int(70 - 58 * t), int(32 - 26 * t)))
d.text((M, 345), 'SEXTA: BINGO DO DONO DE NEGÓCIO', font=F('mono500', 30), fill=LM)
y = 395
for txt, cor in [('Quantas dessas já', BR), ('aconteceram com você?', LM)]:
    d.text((M, y), txt, font=F('pjs800', 66), fill=cor); y += 78
cel = ['Respondeu\ncliente às 23h', '"Vou pensar"\ne sumiu', 'Postou e\nninguém viu',
       'Deu desconto\nsem pedirem', 'Ficou 1 mês\nsem postar', 'Pediram preço\nno direct',
       'Cliente faltou\nna reunião', 'Concorrente\npostando\ntodo dia', 'Não sabia o\nque postar']
gap, cw, ch, y0 = 18, (W - 2 * M - 2 * 18) // 3, 236, 590
for i, t in enumerate(cel):
    x = M + (i % 3) * (cw + gap); yy = y0 + (i // 3) * (ch + gap)
    d.rounded_rectangle((x, yy, x + cw, yy + ch), 26, fill=(10, 30, 14), outline=LM, width=3)
    ls = t.split('\n'); tam = 36
    while max(d.textlength(l, font=F('pjs700', tam)) for l in ls) > cw - 36: tam -= 2
    f = F('pjs700', tam); lh = int(tam * 1.25); ty = yy + (ch - lh * len(ls)) / 2
    for l in ls:
        d.text((x + (cw - d.textlength(l, font=f)) / 2, ty), l, font=f, fill=BR); ty += lh
y = y0 + 3 * ch + 2 * gap + 50
d.text((M, y), 'Tira print, marca as suas', font=F('pjs800', 44), fill=BR)
d.text((M, y + 58), 'e me manda quantas foram.', font=F('pjs800', 44), fill=LM)
print('fim do texto em y =', y + 58 + 50)
im.save('2026-12-04_0905-bingo-v2.jpg', quality=92)
