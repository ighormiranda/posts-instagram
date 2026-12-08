# Versão de 10 slides do cav3.py (a HighLevel só manda 10 imagens pro Instagram): pula o slide 8.
# Uso: python3 ferramentas/cav3_10.py roteiro.json pasta_saida ferramentas
import sys, json, os
sys.path.insert(0, sys.argv[3]); import cav3
from PIL import ImageDraw
def rodape(d, n, cor=cav3.CINZA):
    f = cav3.MONO(22); d.text((cav3.M, 1296), '@o.ighormiranda', font=f, fill=cor)
    p = f'{n:02d}/10'; d.text((cav3.W - cav3.M - d.textlength(p, font=f), 1296), p, font=f, fill=cor)
cav3.rodape = rodape
r = json.load(open(sys.argv[1])); out = sys.argv[2]; i = r['id'] + '10'
p = lambda n: os.path.join(out, f'{i}_slide{n:02d}.jpg')
for k, t in enumerate(r['telas'], 1): cav3.tela(t, k, p(k))
cav3.quebra_slide(r['quebra'], p(5))
cav3.dev_slide(r['dev'][0], 6, True, p(6)); cav3.dev_slide(r['dev'][1], 7, False, p(7))
# leitura, opiniao, convite com numeração 8, 9, 10
import types
for fn, n, arg in ((cav3.leitura_slide, 8, r['leitura']), (cav3.opiniao_slide, 9, r['opiniao']), (cav3.convite_slide, 10, r['convite'])):
    orig = cav3.rodape
    cav3.rodape = lambda d, _n, cor=cav3.CINZA, n=n: rodape(d, n, cor)
    fn(arg, p(n)); cav3.rodape = orig
print('ok')
