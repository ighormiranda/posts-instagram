import numpy as np, subprocess, sys, wave
SR=48000
SFX='/mnt/project-files/knowledge/claude/edicao-reels-premium/lucao/sfx/'
def load(p):
    d=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(d,np.int16).astype(np.float64)/32768
def trilha(dur,cuts,seed,out):
    t=np.arange(int(SR*dur))/SR; buf=np.zeros_like(t)
    prog=[[[220,261.6,329.6],[174.6,220,261.6],[130.8,164.8,196],[196,246.9,293.7]],
          [[196,246.9,293.7],[164.8,196,246.9],[130.8,164.8,196],[146.8,174.6,220]],
          [[174.6,220,261.6],[196,246.9,293.7],[220,261.6,329.6],[164.8,207.7,246.9]]][seed]
    bass=[[55,43.65,65.4,49],[49,41.2,65.4,36.7],[43.65,49,55,41.2]][seed]
    seg=dur/4
    for i,c in enumerate(prog):
        a=int(i*seg*SR); b=int(min(dur,(i+1)*seg+0.6)*SR); tt=np.arange(b-a)/SR
        env=np.minimum(1,tt/0.8)*np.minimum(1,(b-a)/SR-tt+0.01)
        for f in c: buf[a:b]+=0.05*np.sin(2*np.pi*f*tt)*env+0.015*np.sin(2*np.pi*f*2.001*tt)*env
    bt=60/[96,100,92][seed]
    for k in np.arange(0,dur,bt):
        i=int(k*SR); n=int(0.35*SR); tt=np.arange(min(n,len(buf)-i))/SR
        f=bass[int(k/seg)%4]; buf[i:i+len(tt)]+=0.18*np.sin(2*np.pi*f*tt)*np.exp(-6*tt)
    # fade final
    nf=int(0.8*SR); buf[-nf:]*=np.linspace(1,0,nf)
    wh=load(SFX+'whoosh-short.mp3'); im=load(SFX+'impact-bass-1.mp3')
    def put(x,s,g):
        i=int(s*SR); n=min(len(x),len(buf)-i)
        if n>0: buf[i:i+n]+=g*x[:n]
    for k,c in enumerate(cuts):
        put(wh,max(0,c-0.25),0.35)
        if k==0 or k==len(cuts)-1: put(im,c,0.4)
    x=buf/np.abs(buf).max()*0.7; d=(x*32767).astype(np.int16)
    with wave.open(out,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(d.tobytes())
if __name__=='__main__':
    k,dur,seed=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); cuts=[float(c) for c in sys.argv[4].split(',')]
    trilha(dur,cuts,seed,f'/tmp/{k}-trilha.wav')
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{k}-mudo.mp4','-i',f'/tmp/{k}-trilha.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',f'/tmp/{k}-mix.mp4'],check=True)
    subprocess.run(['python3','/mnt/project-files/knowledge/claude/som-reels/remaster.py',f'/tmp/{k}-mix.mp4',f'{k}-final.mp4'],check=True)
