"""Reels sem gravação (22/12/2026): R1 recesso, R2 superagentes, R3 ninguém editou. Uso: python3 gerar.py r1|r2|r3"""
import sys, math, random
sys.path.insert(0,'/home/claude/posts-instagram/reels/serie-365')
from motor import *
FOT='/home/claude/posts-instagram/fotos/'; HER='/mnt/project-files/personagens-liga/'
LM=(154,224,76); OUT='/home/claude/posts-instagram/reels/sem-gravar-2212/'

def grad_bg(s, c1=(22,40,26), c2=(4,4,4)):
    im=Image.new('RGB',(W,H),c2)
    cx=W*0.5+180*math.sin(s*2.2); cy=H*0.42+120*math.cos(s*1.7)
    glow=Image.new('L',(W//4,H//4),0); gd=ImageDraw.Draw(glow)
    gd.ellipse((cx/4-110,cy/4-110,cx/4+110,cy/4+110),fill=150)
    glow=glow.filter(ImageFilter.GaussianBlur(40)).resize((W,H))
    return Image.composite(Image.new('RGB',(W,H),c1),im,glow)

def bloco(img,t,texto,y,size,chapeu=None,cta=None,inst=False):
    if inst: t=t+5
    yy=y
    if chapeu: draw_block(img,chapeu,yy-80,t,'mono500',38,cor=LM,dest=LM)
    yy=draw_block(img,texto,yy,t,'Anton-Regular',size,dest=LM)
    if cta: draw_block(img,cta,yy+40,t-0.6,'pjs800',48,cor=(4,4,4),dest=(4,4,4),box=LM)

def foto(path,dur,texto,y=980,size=120,chapeu=None,cta=None,inst=False,zoom=1.14,pan=(0,0),crop=None,top=0.5,bot=0.85):
    base=load_bg(path,crop,zoom)
    return {'dur':dur,'bg':lambda t:shade(kb_frame(base,t,zoom,pan),top,bot),
            'draw':lambda img,t:bloco(img,t,texto,y,size,chapeu,cta,inst)}

S=[0]
def txt(dur,texto,y=700,size=120,chapeu=None,cta=None,inst=False,extra=None):
    s0=S[0]; S[0]+=dur
    def dr(img,t):
        if extra: extra(img,t)
        bloco(img,t,texto,y,size,chapeu,cta,inst)
    return {'dur':dur,'bg':lambda t,s0=s0,d=dur:grad_bg(s0+t*d),'draw':dr}

def heroi(path,dur,nome,texto,inst=False):
    art=ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    ah=1420; aw=int(art.width*ah/art.height); art=art.resize((aw,ah),Image.LANCZOS)
    def bg(t):
        z=1+0.06*t; a2=art.resize((int(aw*z),int(ah*z)),Image.BILINEAR)
        im=Image.new('RGB',(W,H),(4,4,4)); im.paste(a2,((W-a2.width)//2,H-a2.height+int(40*t)))
        g=Image.new('L',(1,H))
        for y in range(H): g.putpixel((0,y),255 if y<520 else max(0,int(255*(1-(y-520)/160))))
        return Image.composite(Image.new('RGB',(W,H),(4,4,4)),im,g.resize((W,H)))
    def dr(img,t):
        tt=t+5 if inst else t
        draw_block(img,nome,170,tt,'mono500',44,cor=LM,dest=LM)
        draw_block(img,texto,240,tt-0.15,'Anton-Regular',84,dest=LM,maxw=900)
    return {'dur':dur,'bg':bg,'draw':dr}

def relogio(hora):
    def ex(img,t):
        d=ImageDraw.Draw(img); f=fnt('mono500',150)
        tw=d.textlength(hora,font=f); d.text(((W-tw)/2,330),hora,font=f,fill=(254,254,254))
    return ex

CODE=['cena = foto("sup.jpg", zoom=1.14)','texto("Ninguém editou", cor=BRANCO)','som = trilha(bpm=96, acordes=4)','corte(t=2.6, efeito="whoosh")','legenda.palavra_destaque(LIMA)','render(1080, 1920, fps=30)','capa = quadro(0)','checar_som(-14 LUFS)']
def codigo(img,t):
    d=ImageDraw.Draw(img); f=fnt('mono500',34)
    chars=int(t*55)
    y=250; s=''
    for ln in CODE:
        if chars<=0: break
        s=ln[:chars]; chars-=len(ln)
        d.text((90,y),s,font=f,fill=(120,170,95)); y+=52
    if int(t*3)%2==0: d.rectangle((90+d.textlength(s,font=f)+4,y-50,90+d.textlength(s,font=f)+24,y-10),fill=LM)

R={}
R['r1']=[
 foto(FOT+'club-med/sup-bananeira.jpg',2.8,'Tô de recesso.\n*Meu Instagram, não.*',y=900,size=104,inst=True,pan=(0,-60)),
 txt(3.0,'Um superagente\nacha a notícia,\n*escreve e monta\no post.*',y=760,size=100,extra=relogio('10:13')),
 txt(2.4,'Ele mesmo\n*agenda.*',y=760,size=150,extra=relogio('16:07')),
 txt(2.6,'Meu feed está pronto\n*até janeiro.*',y=760,size=120,chapeu='O RESTO DA SEMANA'),
 foto(FOT+'viagem/piscina.jpg',2.8,'E eu só aprovo\n*pelo celular.*',y=980,size=120),
 txt(3.0,'Quer ver como\nisso funciona\npor dentro?',y=640,size=120,cta='Segue o perfil'),
]
R['r2']=[
 heroi(HER+'Grafite - LP 9x16 (OFICIAL).png',2.8,'MINHA EMPRESA TEM','4 funcionários que *nunca tiram férias.*',inst=True),
 heroi(HER+'Grafite - LP 9x16 (OFICIAL).png',2.6,'1 · GRAFITE','Faz a *arte* de todo post.'),
 heroi(HER+'Olho Vivo - LP 9x16 (OFICIAL).png',2.8,'2 · OLHO VIVO','Confere texto, foto e fonte *antes de publicar.*'),
 heroi(HER+'Replay - LP 9x16 (OFICIAL).png',2.8,'3 · REPLAY','Ouve a call de venda e mostra *onde o cliente esfriou.*'),
 heroi(HER+'Shine e Shadow - LP 9x16 v2 (OFICIAL).png',2.8,'4 · SHINE E SHADOW','Fazem a empresa ser achada no *Google e no ChatGPT.*'),
 txt(3.2,'São superagentes\nde IA.\n*Quem manda sou eu.*',y=520,size=120,cta='Segue o perfil'),
]
R['r3']=[
 txt(2.8,'Ninguém editou\n*este vídeo.*',y=760,size=150,inst=True,extra=codigo),
 txt(2.4,'Sem programa\nde edição.',y=760,size=140,extra=codigo),
 txt(3.0,'O Claude escreveu\no texto e montou\ncada cena *em código.*',y=700,size=110),
 txt(2.6,'A trilha também\n*saiu de código.*',y=760,size=120),
 txt(2.4,'Eu só\n*aprovei.*',y=760,size=160),
 txt(3.0,'Quer ver\ncomo funciona?',y=700,size=130,cta='Segue o perfil'),
]
if __name__=='__main__':
    k=sys.argv[1]; c=R[k]
    if k=='r2':
        import motor
        motor.handle=lambda img: None
        _d=c[-1]['draw']
        def _dr(img,t,_d=_d):
            _d(img,t); d=ImageDraw.Draw(img); f=fnt('mono500',30); tx='@o.ighormiranda'
            d.text(((W-d.textlength(tx,font=f))/2,1320),tx,font=f,fill=(230,230,230))
        c[-1]['draw']=_dr
    total=render(c,OUT+k+'-mudo.mp4',None)
    cuts=[];a=0
    for x in c[:-1]: a+=x['dur']; cuts.append(round(a,2))
    print(k,'dur',total,'cortes',cuts)
