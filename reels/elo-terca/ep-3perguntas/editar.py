import sys; sys.path.insert(0,'/home/claude/posts-instagram/reels/serie-365')
import editor as E
from PIL import Image, ImageDraw, ImageFont
F=E.F; W,H=1080,1920
VINHO=(77,26,34); CREME=(245,236,230); ROSA=(240,185,179)
def cap_png(txt,path):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=E.fnt('pjs800',70)
    sg=E.segs(txt); tw=sum(d.textlength(p,font=f) for p,_ in sg)
    if tw>960: f=E.fnt('pjs800',int(70*960/tw)); tw=sum(d.textlength(p,font=f) for p,_ in sg)
    x=(W-tw)/2
    for p,ds in sg: d.text((x,1560),p,font=f,fill=ROSA if ds else (255,255,255),stroke_width=7,stroke_fill=(0,0,0)); x+=d.textlength(p,font=f)
    im.save(path)
def title_png(lines,path,pos='right'):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    f=ImageFont.truetype(F+'pjs800.ttf',40); f2=ImageFont.truetype(F+'pjs700.ttf',28)
    l1=lines[0].upper(); w1=d.textlength(l1,font=f); x1=W-60-w1-32
    d.rectangle((x1,190,W-60,190+62),fill=VINHO); d.text((x1+16,197),l1,font=f,fill=CREME)
    if len(lines)>1:
        l2=lines[1].upper(); w2=d.textlength(l2,font=f2); x2=W-60-w2-24
        d.rectangle((x2,252,W-60,252+44),fill=CREME); d.text((x2+12,257),l2,font=f2,fill=(142,47,60))
    im.save(path)
E.cap_png=cap_png; E.title_png=title_png
T='/home/claude/posts-instagram/reels/serie-365/r07-lote-3011/tmp/IMG_'
P=[('4630','Três perguntas antes de colocar *IA no WhatsApp* da sua clínica.'),
('4632','Primeiro: o que ela pode *responder sozinha?*'),
('4634','Horário, endereço, como funciona a *primeira consulta.*'),
('4635','Dois: e é aqui que muita gente erra. O que ela *não pode responder?*'),
('4636','Ela não pode responder *dúvida clínica.* Não pode receitar nem uma dipirona.'),
('4638','E não pode *falar mal do concorrente.* Não é assim que a gente ganha cliente.'),
('4639','Três: quando ela passa para um *ser humano de verdade?* Quando perguntam quanto custa. Quando a pessoa fica estressada.'),
('4640','Quando recebe uma *reclamação.* Quando percebe uma *urgência.*'),
('4642','Ou melhor: a qualquer momento que *pedirem.*'),
('4644','Sem essas três respostas, a *IA improvisa.*'),
('4646','Improviso na saúde *é risco.*'),
('4647','E como essa é a *Terça com IA,* na descrição tem um prompt pra te ajudar.'),
('4648','Copia, cola no *ChatGPT ou no Claude,* na IA que você mais usa.'),
('4649','E manda esse vídeo pra quem está pensando em colocar *IA no WhatsApp* da clínica.'),
('4651','E você, já respondeu as três? *Qual foi a mais difícil?* Conta pra mim.')]
pecas=[(T+a+'.mov',b) for a,b in P]
E.build(pecas,['Terça com IA','Ighor Miranda · IA e Automação'],'terca-com-ia-3-perguntas.mp4')
