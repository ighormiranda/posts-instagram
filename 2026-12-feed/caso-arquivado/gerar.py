"""Carrossel CASO ARQUIVADO 01 (Blockbuster x Netflix). 22/12/2026."""
from PIL import Image, ImageDraw, ImageFont
import os
D=os.path.dirname(os.path.abspath(__file__)); F='/home/claude/posts-instagram/ferramentas/fonts/'
W,H=1080,1350; LM=(154,224,76); BG=(18,18,18); BR=(240,240,236); CZ=(150,150,150)
f=lambda n,s: ImageFont.truetype(F+n+'.ttf',s)
def base(n):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    for x in range(0,W,54): d.line((x,0,x,H),fill=(26,26,26))
    for y in range(0,H,54): d.line((0,y,W,y),fill=(26,26,26))
    d.text((80,70),'CASO ARQUIVADO · 01',font=f('mono500',30),fill=LM)
    t='@o.ighormiranda'; d.text((W-80-d.textlength(t,font=f('mono500',30)),70),t,font=f('mono500',30),fill=CZ)
    p=f'{n}/8'; d.text((W-80-d.textlength(p,font=f('mono500',30)),H-100),p,font=f('mono500',30),fill=CZ)
    return im,d
def wrap(d,txt,ft,maxw):
    out=[]
    for para in txt.split('\n'):
        cur=''
        for w in para.split(' '):
            t=(cur+' '+w).strip()
            if d.textlength(t.replace('*',''),font=ft)>maxw and cur: out.append(cur); cur=w
            else: cur=t
        out.append(cur)
    return out
def texto(d,txt,y,size=74,font='Poppins-SemiBold',maxw=920,lh=1.18,cor=BR,x0=80):
    ft=f(font,size)
    for ln in wrap(d,txt,ft,maxw):
        x=x0; dest=False
        for i,part in enumerate(ln.split('*')):
            if part: d.text((x,y),part,font=ft,fill=LM if dest else cor); x+=d.textlength(part,font=ft)
            dest=not dest if i<len(ln.split('*'))-1 else dest
        y+=int(size*lh)
    return y
def ficha(d,linhas,y):
    ft=f('mono500',36)
    for a,b in linhas:
        d.text((80,y),a,font=ft,fill=CZ); d.text((360,y),b,font=ft,fill=BR); y+=58
    return y
def carimbo(im,txt,xy,ang=-8,cor=LM):
    ft=f('Anton-Regular',90); tmp=Image.new('RGBA',(900,200),(0,0,0,0)); td=ImageDraw.Draw(tmp)
    w=td.textlength(txt,font=ft); td.rectangle((10,10,w+50,170),outline=cor,width=8); td.text((30,25),txt,font=ft,fill=cor)
    tmp=tmp.rotate(ang,expand=True,resample=Image.BICUBIC); im.paste(tmp,xy,tmp)
S=[]
# 2
im,d=base(2); y=ficha(d,[('caso nº','01'),('setor','locadora de filmes'),('ano','2000'),('local','Dallas, EUA')],260)
texto(d,'Em 2000, a Blockbuster era a maior rede de locadoras dos EUA.\n\nUma empresa pequena pediu uma reunião com ela.',y+80,64); S.append(im)
# 3
im,d=base(3); y=texto(d,'Os fundadores foram até Dallas com uma proposta:',300,64,cor=CZ)
y=texto(d,'vender a empresa deles por *US$ 50 milhões.*',y+30,92)
texto(d,'A empresa se chamava Netflix.',y+80,64); S.append(im)
# 4
im,d=base(4); carimbo(im,'NEGADO',(150,330)); y=texto(d,'A Blockbuster disse não.',640,92)
texto(d,'Um dos fundadores, Marc Randolph, conta que a proposta foi recebida com risada.',y+40,56,cor=CZ); S.append(im)
# 5
im,d=base(5); d.text((80,300),'2010',font=f('Anton-Regular',300),fill=LM)
texto(d,'Dez anos depois, a Blockbuster pediu falência.\n\nA Netflix virou um dos maiores serviços de streaming do mundo.',700,62); S.append(im)
# 6
im,d=base(6); y=texto(d,'O erro não foi falta de dinheiro.',320,80,cor=CZ)
texto(d,'Foi achar que o cliente ia continuar *indo até a loja.*',y+40,92); S.append(im)
# 7
im,d=base(7); d.text((80,240),'SALVA ESTE',font=f('mono500',36),fill=LM)
y=texto(d,'3 perguntas pra sua empresa não virar caso arquivado:',300,66)
for i,q in enumerate(['O meu cliente ainda me procura do mesmo jeito que há 5 anos?','O que um concorrente novo faria com IA no meu negócio?','Que tarefa minha uma IA já faria hoje?']):
    d.text((80,y+48),f'0{i+1}',font=f('Anton-Regular',70),fill=LM); y=texto(d,q,y+58,50,maxw=800,x0=190)
S.append(im)
# 8
im,d=base(8); y=texto(d,'A tecnologia muda.\nO cliente muda junto.',360,92)
y=texto(d,'Quem espera pra ver vira caso arquivado.',y+50,64,cor=CZ)
d.rounded_rectangle((80,y+80,700,y+180),20,fill=LM); d.text((115,y+98),'Segue o perfil',font=f('pjs800',56),fill=(10,10,10))
texto(d,'Me conta: qual empresa você viu ficar pra trás?',y+260,48,cor=CZ); S.append(im)
# capa: teste + arrasta
c=Image.open('/mnt/project-files/instagram-ighor/referencias/teste-caso-arquivado-capa.jpg').convert('RGB'); cd=ImageDraw.Draw(c)
t='arrasta'; ft=f('mono500',34); cd.text((380,896),t,font=ft,fill=LM); x=380+cd.textlength(t,font=ft)+18; cd.polygon([(x,900),(x,936),(x+28,918)],fill=LM)
c.save(D+'/ca01_slide01.jpg',quality=92)
for i,im in enumerate(S): im.save(D+f'/ca01_slide{i+2:02d}.jpg',quality=92)
