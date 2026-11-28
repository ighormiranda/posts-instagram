import sys, math, subprocess
sys.path.insert(0,'..')
from motor import W,H,FPS,fnt,ease
from PIL import Image, ImageDraw, ImageFilter
LM=(154,224,76); BR=(254,254,254); CZ=(150,150,150)
COLS=[('Só anúncio','paga, aparece.\nparou, sumiu.',1),('Anúncio +\npost todo dia','o cliente\nlembra de você.',2),('Anúncio + post\n+ IA no WhatsApp','ninguém fica\nsem resposta.',3)]
DUR=8.0
def bg():
    im=Image.new('RGB',(W,H),(4,4,4)); g=Image.new('L',(W//4,H//4),0); d=ImageDraw.Draw(g)
    d.ellipse((W//8-120,H//8-160,W//8+120,H//8+40),fill=70); g=g.filter(ImageFilter.GaussianBlur(50)).resize((W,H))
    return Image.composite(Image.new('RGB',(W,H),(20,46,24)),im,g)
BASE=bg()
def frame(t):
    im=BASE.copy(); d=ImageDraw.Draw(im)
    f=fnt('Anton-Regular',96); p=ease(t/0.5)
    title='O que traz mais cliente?'; tw=d.textlength(title,font=f)
    d.text(((W-tw)/2,230-30*(1-p)),title,font=f,fill=BR)
    floor=1330; cw=280; gap=40; x0=(W-(3*cw+2*gap))/2
    for i,(nome,sub,n) in enumerate(COLS):
        start=0.7+i*1.6; q=ease((t-start)/0.6)
        if q<=0: continue
        x=x0+i*(cw+gap)
        # coluna crescendo
        hmax=170*n+40; h=int(hmax*q)
        col=LM if i==2 else (90,150,60) if i==1 else (70,90,70)
        d.rounded_rectangle((x,floor-h,x+cw,floor),22,fill=col)
        # +R$ empilhados
        fr=fnt('pjs800',54)
        for k in range(n):
            qk=ease((t-start-0.45-k*0.25)/0.35)
            if qk<=0: continue
            y=floor-h-80-k*78-(1-qk)*40
            lab='+ R$'; lw=d.textlength(lab,font=fr)
            d.text((x+(cw-lw)/2,y),lab,font=fr,fill=LM if i==2 else BR)
        # nome e sub
        fn=fnt('pjs800',35); yy=floor+30
        for line in nome.split('\n'):
            lw=d.textlength(line,font=fn); d.text((x+(cw-lw)/2,yy),line,font=fn,fill=BR); yy+=44
        fs=fnt('pjs500',30); yy+=8
        for line in sub.split('\n'):
            lw=d.textlength(line,font=fs); d.text((x+(cw-lw)/2,yy),line,font=fs,fill=CZ); yy+=38
    fh=fnt('mono500',30); s='@o.ighormiranda'; d.text(((W-d.textlength(s,font=fh))/2,1700),s,font=fh,fill=(200,200,200))
    return im
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-c:a','aac','-movflags','+faststart','r06-anuncio-conteudo-ia.mp4'],stdin=subprocess.PIPE)
for k in range(int(DUR*FPS)): p.stdin.write(frame(k/FPS).tobytes())
p.stdin.close(); p.wait()
frame(7.5).save('r06-ultimo-quadro.jpg',quality=90)
print('ok')
