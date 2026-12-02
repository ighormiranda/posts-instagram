"""Carrossel modelado no @victorfortunatoo_: contraste de duas fotos + lente de psicologia + pergunta."""
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
W,H=1080,1350; FOT='/home/claude/posts-instagram/fotos/'; FN='/home/claude/posts-instagram/ferramentas/fonts/'
LM=(154,224,76)
serif=lambda s: ImageFont.truetype(FN+'ebg.ttf',s); serifi=lambda s: ImageFont.truetype(FN+'ebgi.ttf',s)
mono=lambda s: ImageFont.truetype(FN+'mono500.ttf',s)
def foto(p,w,h,cy=0.35):
    return ImageOps.fit(ImageOps.exif_transpose(Image.open(FOT+p)).convert('RGB'),(w,h),centering=(0.5,cy))
def grad(im,y0,y1):
    ov=Image.new('L',(1,y1-y0)); 
    for y in range(y1-y0): ov.putpixel((0,y),int(235*(y/(y1-y0))**1.3))
    ov=ov.resize((im.width,y1-y0)); blk=Image.new('RGB',(im.width,y1-y0),(0,0,0))
    im.paste(blk,(0,y0),ov)
def centro(d,linhas,ybase,f,cor=(255,255,255),lh=None):
    lh=lh or int(f.size*1.18); y=ybase-lh*len(linhas)
    for l in linhas:
        tw=d.textlength(l,font=f); x=(W-tw)/2
        d.text((x,y),l,font=f,fill=cor,stroke_width=3,stroke_fill=(0,0,0)); y+=lh
def rodape(d,n,tot,cor=(220,220,220)):
    f=mono(22); d.text((70,H-62),'@o.ighormiranda',font=f,fill=cor); p=f'{n:02d}/{tot:02d}'; d.text((W-70-d.textlength(p,font=f),H-62),p,font=f,fill=cor)
def split(a,ta,b,tb,out,n,tot,cya=0.3,cyb=0.35):
    im=Image.new('RGB',(W,H)); h=H//2
    im.paste(foto(a,W,h,cya),(0,0)); im.paste(foto(b,W,H-h,cyb),(0,h))
    grad(im,h-300,h); grad(im,H-330,H)
    d=ImageDraw.Draw(im); d.line((0,h,W,h),fill=LM,width=4)
    centro(d,ta,h-40,serif(50)); centro(d,tb,H-95,serif(50)); rodape(d,n,tot); im.save(out,quality=92)
def texto(chapeu,linhas,out,n,tot,sub=None,fundo=(8,8,8)):
    im=Image.new('RGB',(W,H),fundo); d=ImageDraw.Draw(im)
    f=serif(74); lh=int(74*1.15); total=lh*len(linhas)+(60+len(sub)*58 if sub else 0)
    y=(H-total)//2
    if chapeu:
        fm=mono(26); tw=d.textlength(chapeu.upper(),font=fm); d.text(((W-tw)/2,y-80),chapeu.upper(),font=fm,fill=LM)
    for l in linhas:
        dest=l.startswith('*'); l=l.strip('*'); ff=serifi(74) if dest else f
        tw=d.textlength(l,font=ff); d.text(((W-tw)/2,y),l,font=ff,fill=LM if dest else (245,245,240)); y+=lh
    if sub:
        y+=60; fs=serif(42)
        for l in sub:
            tw=d.textlength(l,font=fs); d.text(((W-tw)/2,y),l,font=fs,fill=(190,190,185)); y+=58
    rodape(d,n,tot); im.save(out,quality=92)
def foto_full(p,linhas,out,n,tot,cy=0.3):
    im=foto(p,W,H,cy); grad(im,H-620,H); d=ImageDraw.Draw(im)
    centro(d,linhas,H-130,serif(58)); rodape(d,n,tot); im.save(out,quality=92)

T=7; A='estudio-blazer-azul/retrato-bracos-cruzados.jpg'; B='club-med/ski-orelha.jpg'
split(A,['Blazer e braços cruzados.','Pra muita gente, cara de quem cobra caro.'],
      B,['Esqui aquático e careta.','Pra muita gente, cara de quem não trabalha.'],'s01.jpg',1,T,0.25,0.3)
texto(None,['As duas fotos são','da mesma pessoa.','*Eu.*'],'s02.jpg',2,T,sub=['Mesmo cérebro, mesmo trabalho.','Só mudou a roupa e o cenário.'])
texto('Princeton, 2006',['Um décimo de segundo','olhando um rosto','*já basta pra julgar.*'],'s03.jpg',3,T,
      sub=['Pesquisadores mostraram que, em 100 milissegundos,','a gente já decide se a pessoa parece','confiável e competente. Mais tempo','quase não muda a opinião.'])
texto('No Instagram',['Seu perfil é','esse décimo','*de segundo.*'],'s04.jpg',4,T,sub=['Quem chega pela primeira vez olha a foto,','três posts e decide se fica.','Ninguém lê seu currículo antes.'])
texto('O erro dos dois lados',['Só sério parece distante.','Só divertido','*parece amador.*'],'s05.jpg',5,T,sub=['Quem segue alguém segue uma pessoa inteira,','não um cargo.'])
foto_full('club-med/sup-bananeira.jpg',['Por isso aqui você vai ver os dois:','quem monta sistema de IA pra clínica','e quem tenta plantar bananeira na prancha.'],'s06.jpg',6,T,0.4)
texto(None,['Qual das duas fotos','você seguiria','*primeiro?*'],'s07.jpg',7,T,sub=['Me conta aqui nos comentários.','E se quer ver as duas versões,','siga @o.ighormiranda.'])
