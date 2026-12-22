"""Reels 'corrida de barras' das IAs (Sensor Tower, 3º tri 2026 vs 2025). 22/12/2026."""
import sys; sys.path.insert(0,'/home/claude/posts-instagram/reels/serie-365'); sys.path.insert(0,'.')
from gerar import *
DADOS=[('Claude',1260,(217,119,87)),('Meta AI',675,(70,130,255)),('Gemini',166,(120,170,255)),('ChatGPT',70,(200,200,200)),('Perplexity',-5,(32,180,170))]
X0,Y0,BW,BH,GAP=90,560,620,110,50
def barras(img,p,real=None,rot=True):
    d=ImageDraw.Draw(img); fl=fnt('pjs800',44); fv=fnt('Anton-Regular',64)
    vals=[(n,v*p,c) for n,v,c in DADOS]
    ordem=sorted(vals,key=lambda x:-x[1])
    for i,(n,v,c) in enumerate(ordem):
        y=Y0+i*(BH+GAP)+40
        d.text((X0,y-52),n,font=fl,fill=(240,240,240))
        w=max(8,BW*max(v,0)/1260)
        if real==n or real is None: col=c
        else: col=tuple(int(k*0.35) for k in c)
        d.rounded_rectangle((X0,y,X0+w,y+BH-40),12,fill=col)
        lab=(f'+{int(round(v)):,}%' if v>=0 else f'{int(round(v))}%').replace(',','.')
        if rot: d.text((X0+w+20,y-8),lab,font=fv,fill=(254,254,254))
def fonte(img):
    d=ImageDraw.Draw(img); f=fnt('mono500',26)
    d.text((90,470),'Usuários por mês, 3º tri 2026 x 2025. Fonte: Sensor Tower',font=f,fill=(170,170,170))
def cena(dur,titulo,ini,fim,real=None,size=96,s0=0,cta=None,y=250,mostra=True):
    def dr(img,t):
        if mostra:
            p=ini+(fim-ini)*ease(t/max(0.01,dur*0.8)) if fim!=ini else fim
            barras(img,p,real,rot=(s0>0)); fonte(img)
        bloco(img,t+(5 if s0==0 else 0),titulo,y,size,cta=cta)
    return {'dur':dur,'bg':lambda t,s=s0,d=dur:grad_bg(s+t*d),'draw':dr}
C=[cena(2.6,'Qual IA mais\n*cresceu em 2026?*',0.06,0.06,s0=0),
   cena(5.0,'Qual IA mais\n*cresceu em 2026?*',0.06,1.0,s0=2.6),
   cena(3.0,'*Claude:* +1.260%\nem um ano.',1.0,1.0,real='Claude',s0=7.6),
   cena(3.2,'Mas o maior ainda\né o ChatGPT:\n*1,4 bilhão* de\nusuários por mês.',1,1,real='ChatGPT',s0=10.6,size=100,y=640,mostra=False),
   cena(3.4,'Seu cliente já\npergunta pra IA.\n*Ela indica a\nsua empresa?*',1,1,s0=13.8,size=104,y=560,cta='Segue o perfil',mostra=False)]
import motor
if __name__=='__main__':
    total=render(C,OUT+'r4-mudo.mp4',None)
    a=0;cuts=[]
    for x in C[:-1]: a+=x['dur']; cuts.append(round(a,2))
    print('r4',total,cuts)
