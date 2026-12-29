"""Chamada 15h22 dos carrosséis de prompt. Uso: python3 chamada_prompt.py DATA CAPA.jpg 'linha com *destaque*' NOME (rodar de stories/2026-11-mes)."""
import sys
src = open('mes.py').read().split("BN='BLACK")[0]
exec(src)
OUT = '/home/claude/posts-instagram/stories/2027-01/'
date, cover, linha, nome = sys.argv[1:5]
im = Image.new('RGBA', (W, H), PR + (255,)); d = ImageDraw.Draw(im)
capa.tracked(d, (M, 210), 'POST NOVO NO PERFIL', fnt('mono500', 32), LM)
cov = Image.open(cover).convert('RGB').resize((800, 1000))
im.paste(cov, ((W - 800) // 2, 300))
d.rounded_rectangle(((W - 800) // 2 - 4, 296, (W + 800) // 2 + 4, 1304), 18, outline=LM, width=4)
capa.draw_title(d, segs(linha.replace('\\n', '\n')), M, 1380, fnt('pjs800', 58), 900, {'b': BR, 'd': LM}, 68)
cta_emoji(im, d, 1560, 'Vai lá no perfil ver', '👆')
handle(d); save(im, date, '1522', nome)
