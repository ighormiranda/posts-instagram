"""Trilhas e efeitos sintetizados (sem direitos de terceiros). Uso: synth.py claudinho|calmo duracao saida.wav [cortes...]"""
import sys, numpy as np, wave
SR=44100
def tone(f,d,a=0.3,wave_='sq',decay=6):
    t=np.arange(int(SR*d))/SR
    if wave_=='sq': s=np.sign(np.sin(2*np.pi*f*t))*0.6
    elif wave_=='tri': s=2/np.pi*np.arcsin(np.sin(2*np.pi*f*t))
    else: s=np.sin(2*np.pi*f*t)
    env=np.exp(-decay*t)*np.minimum(1,t*200)
    return s*env*a
def sweep(f0,f1,d,a=0.25):
    t=np.arange(int(SR*d))/SR; f=np.linspace(f0,f1,len(t)); ph=2*np.pi*np.cumsum(f)/SR
    return np.sign(np.sin(ph))*0.5*a*np.minimum(1,(d-t)*30)*np.minimum(1,t*300)
def add(buf,s,t):
    i=int(t*SR); j=min(len(buf),i+len(s)); buf[i:j]+=s[:j-i]
def loop(dur,bpm,notes,bass,wave_='tri',a=0.09):
    buf=np.zeros(int(SR*dur)); beat=60/bpm; n=0; t=0.0
    while t<dur:
        add(buf,tone(notes[n%len(notes)],beat*0.9,a,wave_,decay=4),t)
        if n%2==0: add(buf,tone(bass[(n//2)%len(bass)],beat*1.8,a*1.2,'sin',decay=2),t)
        if n%2==1:  # chimbal
            add(buf,np.random.randn(int(SR*0.03))*np.exp(-np.arange(int(SR*0.03))/300)*0.04,t)
        t+=beat/2 if wave_=='sq' else beat; n+=1
    return buf
def save(buf,path):
    buf=buf/max(1e-6,np.abs(buf).max())*0.8
    d=(buf*32767).astype(np.int16)
    with wave.open(path,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())
kind,dur,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]; cuts=[float(x) for x in sys.argv[4:]]
if kind=='claudinho':
    C=[523,659,784,659,587,698,880,698]  # melodia de 8 bits
    buf=loop(dur,128,C,[131,147,165,147],'sq',0.05)
    for k,c in enumerate(cuts):
        if k==len(cuts)-1:  # "womp womp" no fim
            for i,f in enumerate([392,370,349,330]): add(buf,tone(f,0.5 if i<3 else 0.9,0.35,'sq',2),c+0.25+i*0.45)
        else:
            add(buf,sweep(400,1400,0.18),c); add(buf,tone(1568,0.08,0.25,'sq',30),c+0.2); add(buf,tone(1175,0.08,0.25,'sq',30),c+0.3)
else:
    buf=loop(dur,84,[440,523,659,587,523,494,440,392],[110,131,147,98],'tri',0.06)
    for c in cuts: add(buf,np.random.randn(int(SR*0.25))*np.exp(-np.arange(int(SR*0.25))/2500)*0.05,c)  # whoosh leve
fade=np.minimum(1,np.minimum(np.arange(len(buf))/(SR*0.3),(len(buf)-np.arange(len(buf)))/(SR*0.6)))
save(buf*fade,out)
