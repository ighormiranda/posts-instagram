from PIL import Image, ImageDraw, ImageFont
F='/home/claude/posts-instagram/ferramentas/fonts/'
fnt=lambda n,s: ImageFont.truetype(F+n+'.ttf',s)
W,H=1080,1350
BR,PR,VD,LM=(254,254,254),(4,4,4),(30,130,42),(154,224,76)
CARD=(244,246,242); CINZA=(70,70,70)
im=Image.new('RGB',(W,H),BR); d=ImageDraw.Draw(im)
emo=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
def emoji(ch,x,y,size):
    t=Image.new('RGBA',(140,140),(0,0,0,0)); ImageDraw.Draw(t).text((6,6),ch,font=emo,embedded_color=True)
    t=t.crop(t.getbbox()).resize((size,size),Image.LANCZOS); im.paste(t,(x,y),t)
# topo
d.text((60,52),'MUSE · A IA DA META',font=fnt('mono500',26),fill=VD)
y=92
for line in ['10 coisas que o Muse','faz pelo seu negócio']:
    d.text((60,y),line,font=fnt('pjs800',68),fill=PR); y+=78
d.text((60,y+8),'(e quase ninguém usa)',font=fnt('pjs800',44),fill=VD)
d.text((60,y+70),'Ele entra no seu Instagram e trabalha por você.',font=fnt('pjs500',30),fill=CINZA)
# mascote: espaço reservado (logo M)
cx,cy=905,175
d.ellipse([cx-120,cy-120,cx+120,cy+120],fill=LM)
d.text((cx,cy+6),'M',font=fnt('pjs800',170),fill=PR,anchor='mm')
items=[('📊','Lê os seus números','Mostra quem vê, quem segue e o que deu certo.'),
('⏰','Diz a melhor hora','Diz o dia e a hora em que seu público está online.'),
('🎬','Explica o Reels fraco','Mostra onde as pessoas saíram e o que mudar.'),
('💡','Dá ideias da semana','7 posts prontos, com a primeira frase.'),
('💬','Cuida dos comentários','Acha quem ficou sem resposta e sugere o texto.'),
('🔍','Espia concorrentes','Compara preço, nota no Google e promessa.'),
('📩','Traz cliente de volta','Escreve a mensagem para quem sumiu.'),
('📬','E-mail e agenda','Separa o que é urgente e avisa conflito.'),
('🛒','Pesquisa preço','Acha o mais barato, com frete. Você aprova.'),
('🔁','Trabalha sozinha','Toda segunda te manda o resumo da semana.')]
x0s=[50,550]; y0=395; ch=136; cw=480; gap=14
for k,(e,t,s) in enumerate(items):
    col=k%2; row=k//2; x=x0s[col]; yy=y0+row*(ch+gap)
    d.rounded_rectangle([x,yy,x+cw,yy+ch],radius=22,fill=CARD)
    d.rounded_rectangle([x+20,yy+22,x+82,yy+64],radius=12,fill=PR)
    d.text((x+51,yy+43),f'{k+1:02d}',font=fnt('pjs800',28),fill=LM,anchor='mm')
    emoji(e,x+cw-74,yy+16,56)
    fs=29
    while d.textlength(t,font=fnt('pjs800',fs))>cw-96-84: fs-=1
    d.text((x+96,yy+43),t,font=fnt('pjs800',fs),fill=PR,anchor='lm')
    # quebra do subtítulo
    f=fnt('pjs500',23); words=s.split(); lines=[];cur=''
    for w in words:
        if d.textlength((cur+' '+w).strip(),font=f)>cw-120: lines.append(cur);cur=w
        else: cur=(cur+' '+w).strip()
    lines.append(cur)
    for i,l in enumerate(lines[:2]): d.text((x+26,yy+80+i*29),l,font=f,fill=CINZA)
# CTA
cy0=y0+5*(ch+gap)+12
d.rounded_rectangle([50,cy0,1030,cy0+110],radius=55,fill=PR)
emoji('💬',90,cy0+25,70)
d.text((185,cy0+22),'Comenta "MUSE"',font=fnt('pjs800',42),fill=LM)
d.text((185,cy0+70),'que eu te mando os 10 pedidos prontos.',font=fnt('pjs500',30),fill=BR)
d.text((W-60,H-18),'@o.ighormiranda',font=fnt('pjs700',24),fill=CINZA,anchor='rs')
im.save('muse10.jpg',quality=93); print(cy0+120)
