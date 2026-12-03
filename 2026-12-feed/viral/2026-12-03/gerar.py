"""Viral 03/12/2026: Retrospectiva do Spotify. Usa ferramentas/cav3.py; telas partidas tipográficas escuras (preto em cima, grafite embaixo, linha verde)."""
import sys, os, json
sys.path.insert(0, '/home/claude/posts-instagram/ferramentas')
import cav3
from PIL import Image, ImageDraw
def tela(t, n, out):
    W,H,M=cav3.W,cav3.H,cav3.M
    im=Image.new('RGB',(W,H),cav3.PRETO); d=ImageDraw.Draw(im); h=(H-6)//2
    for i,k in enumerate(('cima','baixo')):
        y0=0 if i==0 else h+6
        d.rectangle((0,y0,W,y0+h),fill=cav3.PRETO if i==0 else (26,28,26))
        tam=70
        while cav3.altura(d,t[k],cav3.SER(tam),cav3.SERI(tam),W-2*M,int(tam*1.14))>2*int(tam*1.14) and tam>48: tam-=2
        lh=int(tam*1.14); hh=cav3.altura(d,t[k],cav3.SER(tam),cav3.SERI(tam),W-2*M,lh)
        topo=y0+h-90-(40 if i==1 else 0)-hh   # serifa no pé de cada metade
        cav3.escreve(d,t[k],M,topo,cav3.SER(tam),cav3.SERI(tam),cav3.BRANCO,cav3.LIMA,W-2*M,lh,centro=True)
    d.rectangle((0,h,W,h+6),fill=cav3.LIMA); cav3.rodape(d,n,cav3.CINZA); im.save(out,quality=92)
cav3.tela=tela
aqui=os.path.dirname(os.path.abspath(__file__))
print(cav3.render(json.load(open(os.path.join(aqui,'roteiro.json'))),aqui))
