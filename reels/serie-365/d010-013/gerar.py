import sys, os
sys.path.insert(0,'/home/claude/posts-instagram/reels/serie-365')
os.chdir('/home/claude/posts-instagram/reels/serie-365')
import amostras as A   # reaproveita grad_bg, cena_txt, foto_cena, pessoal (não renderiza: argv controla)
from motor import *
FOT=A.FOT; LM=A.LM; D='d010-013/'
CL=FOT+'avatar-claudinho/'
BGC=Image.open(CL+'assustado-celular-1.png').convert('RGB').getpixel((5,5))
def claud(path,dur,quem,fala,cta=None,flip=False):
    src=Image.open(path).convert('RGBA'); s=700; src=src.resize((s,s),Image.LANCZOS)
    if flip: src=ImageOps.mirror(src)
    def bg(t): return Image.new('RGB',(W,H),BGC)
    def dr(img,t):
        b=int(12*math.sin(t*6)); img.paste(src,((W-s)//2,800+b),src)
        yy=draw_block(img,quem,300,t,'mono500',40,cor=LM,dest=LM)
        yy=draw_block(img,fala,yy+10,t,'pjs800',66,cor=(254,254,254),dest=LM,lh=1.15)
        if cta: draw_block(img,cta,1680,t-0.6,'pjs800',46,cor=(4,4,4),dest=(4,4,4),box=LM,align='center')
    return {'dur':dur,'bg':bg,'draw':dr}
def frame(path,dur,texto,chapeu=None,cta=None):
    return A.foto_cena(path,dur,texto,chapeu=chapeu,cta=cta,dest=LM,size=96,y=1060,zoom=1.06)
q=sys.argv[1:] or ['10','11','12','13']
if '10' in q:
    A.T0[0]=0
    c=[A.pessoal(FOT+'escritorio/em-pe-escritorio-janela.jpg',2.6,'Postei todo dia\npor *60 dias.*','Rumo aos 10 mil · o que o painel mostrou',size=100),
       A.cena_txt(2.8,'*+506%*\nde visualizações.',size=150,chapeu='38.430 EM 60 DIAS'),
       A.cena_txt(2.6,'E os seguidores?\n*+5.*',size=150,chapeu='80 ENTRARAM · 75 SAÍRAM'),
       A.cena_txt(3.2,'*88%* de quem viu\njá me seguia.',size=130,chapeu='FALTOU GENTE NOVA'),
       A.cena_txt(3.0,'Por isso a série\n*1/365:* um Reels\npor dia pra quem\nainda não me conhece.',size=104),
       A.cena_txt(3.2,'Meta: *10 mil.*\nEm 29/11: 1.918.',size=130,chapeu='FONTE: MEU PAINEL, 1/10 A 29/11',cta='Me segue e acompanha')]
    render(c,D+'d010-60-dias.mp4',10)
if '11' in q:
    c=[claud(CL+'assustado-celular-1.png',2.6,'O DONO, SEXTA, 18H:','"Claudinho, só um\n*ajustezinho* no post\nde amanhã."'),
       claud(CL+'assustado-celular-2.png',2.8,'O AJUSTEZINHO:','Trocar a foto, a legenda,\no horário, a cor\n*e o tema.*'),
       claud(CL+'sem-graca-celular-transparente.png',2.6,'CLAUDINHO:','"Feito. E já agendei\n*os 3 de amanhã.*"'),
       claud(CL+'assustado-celular-3.png',3.2,'O DONO, 18H05:','"Agora volta\n*como estava?*"',cta='Marca o sócio que faz isso')]
    render(c,D+'d011-claudinho-ajustezinho.mp4',11)
if '12' in q:
    A.T0[0]=0
    c=[A.cena_txt(2.3,'Seu cliente\nnão te esqueceu\n*porque você é ruim.*'),
       A.cena_txt(2.2,'Ele esqueceu\n*porque você sumiu.*',size=140),
       A.cena_txt(2.8,'3 posts por semana:\n*12 lembranças* no mês.\nUm por dia: *30.*',size=112,chapeu='A CONTA'),
       A.cena_txt(3.0,'Quem aparece\ntodo dia\n*é lembrado.*',size=150,cta='Segue pra dica de amanhã')]
    render(c,D+'d012-quem-aparece.mp4',12)
if 'retro' in q:
    F2='d010-013/fr/'
    c=[A.cena_txt(2.2,'*Primeira semana*\nda série 1/365.\nOs melhores\nmomentos.',size=120,chapeu='RETROSPECTIVA'),
       frame(F2+'r01.jpg',1.8,'Dia 1 · Os grandes\npostam *3 vezes* por dia.'),
       frame(F2+'r02.jpg',1.8,'Dia 2 · Eu já fui\no *Nick* dos Backstreet Boys.'),
       frame(F2+'r03.jpg',1.8,'Dia 3 · O que eu não\nfaço mais *na mão.*'),
       frame(F2+'r04.jpg',1.8,'Dia 4 · A Flora já sabe\no que *pode e não pode.*'),
       frame(F2+'r05.jpg',1.8,'Dia 5 · Comissão\ne a decisão do *TST.*'),
       A.cena_txt(2.8,'Qual foi o\n*seu preferido?*',size=140,cta='Comenta o número do dia')]
    render(c,D+'extra-retrospectiva.mp4',None)
if '13' in q:
    A.T0[0]=0
    c=[A.cena_txt(2.4,'3 sinais de que\no seu perfil\n*parece fechado.*',size=120,chapeu='CONFERE O SEU'),
       A.cena_txt(2.8,'*1.* O último post\ntem mais de\numa semana.',size=120),
       A.cena_txt(2.8,'*2.* A bio não diz\no que você faz\ne pra quem.',size=120),
       A.cena_txt(2.8,'*3.* Comentário\nsem resposta\nhá dias.',size=120),
       A.cena_txt(3.2,'Quem chega no seu perfil\ndecide em segundos\n*se você ainda existe.*',size=96,cta='Salva e confere o seu agora')]
    render(c,D+'d013-perfil-fechado.mp4',13)
print('ok')
