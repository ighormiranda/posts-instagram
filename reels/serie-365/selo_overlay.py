"""Põe o selo DIA N/365 (topo, centro) num Reels já editado. Uso: python3 selo_overlay.py entrada.mp4 N saida.mp4"""
import sys, subprocess
from PIL import Image, ImageDraw, ImageFont
F='/home/claude/posts-instagram/ferramentas/fonts/'
def selo_png(n,path,cor=(154,224,76)):
    W,H=1080,1920; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    f=ImageFont.truetype(F+'mono500.ttf',34); txt=f'DIA {n}/365'; tw=d.textlength(txt,font=f)
    bw=tw+44+26; x0=(W-bw)/2; y0=120
    d.rounded_rectangle((x0,y0,x0+bw,y0+64),32,fill=(4,4,4,235))
    d.ellipse((x0+18,y0+23,x0+34,y0+39),fill=cor)
    d.text((x0+44,y0+10),txt,font=f,fill=(254,254,254)); im.save(path)
if __name__=='__main__':
    src,n,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]
    selo_png(n,'/tmp/selo.png')
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i','/tmp/selo.png','-filter_complex','[0:v][1:v]overlay=0:0','-c:v','libx264','-preset','medium','-crf','23','-maxrate','6M','-bufsize','12M','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',out],check=True)
