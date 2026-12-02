"""Reels extra: POV 'mas você fala muito bem' + erros de gravação. Sem selo (fora da série 1/365).
Cortes e legendas a partir das transcrições Apify (datasets lVzQZzIqUSloGqsFS, S9xQzKscjFyEdkf1M, RKxGRNkaFM0Jy64ol)."""
import sys, os, subprocess, numpy as np, wave
sys.path.insert(0, '/home/claude/posts-instagram/reels/serie-365')
from editor import chunks, cap_png, fnt, W, H, LM
from PIL import Image, ImageDraw

A = '/mnt/user-data/attachments/6b783e31-48d9-5fd3-b925-355c9d9bd392/'
U = '/mnt/user-data/uploads/'
L = '/home/claude/posts-instagram/reels/serie-365/r07-lote-3011/tmp/'

# (arquivo, ini, fim, [(a, b, texto)] em tempo local do arquivo)
PECAS = [
    ('/mnt/user-data/attachments/6b783e31-48d9-5fd3-b925-355c9d9bd392/f64432b1-IMG_4668.mov', 0.35, 20.2, [
        (0.56, 2.96, 'O Afonso Molina sempre faz uns vídeos assim.'),
        (2.96, 8.24, 'Ele fala olhando para cá, *para o lado.* De alguma forma isso me atrai,'),
        (8.24, 11.28, 'cara. Eu não sei se vocês já viram a galera que faz vídeos assim.'),
        (11.28, 15.52, 'E eu estou testando esse modelo para ver se ele realmente vai me trazer *mais visualização, mais seguidor.*'),
        (17.68, 19.84, 'Então, *me segue aí* para ver se deu certo.')]),
]
FINAL = 1   # a versão limpa, que "vai pro ar"

def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)

def topo(linhas, path, cor=(255, 255, 255)):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y = 300
    bw = max(d.textlength(t, font=fnt('pjs800', s)) for t, s, _ in linhas) + 90
    bh = sum(s + 22 for _, s, _ in linhas) + 50
    d.rounded_rectangle(((W-bw)/2, y-30, (W+bw)/2, y-30+bh), 36, fill=(4, 4, 4, 225))
    for txt, tam, c in linhas:
        f = fnt('pjs800', tam); tw = d.textlength(txt, font=f)
        d.text(((W-tw)/2, y), txt, font=f, fill=c); y += tam + 22
    im.save(path)

def beep(d, path):
    sr = 44100; n = int(sr*d); t = np.arange(n)/sr
    x = (0.35*np.sin(2*np.pi*1000*t)*np.minimum(1, np.minimum(t, d-t)/0.01)*32767).astype(np.int16)
    st = np.repeat(x[:, None], 2, 1)
    w = wave.open(path, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(st.tobytes()); w.close()

os.makedirs('tmp', exist_ok=True)
parts, caps, spans, t0 = [], [], [], 0.0
beep(0.14, 'tmp/beep.wav')
for i, (src, a, b, segs) in enumerate(PECAS):
    o = f'tmp/p{i}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', src,
                    '-vf', 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1',
                    '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-ar', '44100', '-ac', '2',
                    '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-c:a', 'aac', '-b:a', '160k', o], check=True)
    d = dur(o)
    for (sa, sb, tx) in segs:
        sa, sb = max(sa, a) - a, min(sb, b) - a
        ch = chunks(tx); tot = sum(len(c.replace('*', '')) for c in ch); tt = t0 + sa
        for c in ch:
            dd = (sb - sa) * len(c.replace('*', '')) / tot; caps.append((tt, tt + dd, c)); tt += dd
    parts.append(o); spans.append((t0, t0 + d)); t0 += d

with open('tmp/list.txt', 'w') as f:
    for p in parts: f.write(f"file '{os.path.abspath(p)}'\n")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'tmp/list.txt', '-c', 'copy', 'tmp/base.mp4'], check=True)

topo([('TESTE:', 60, LM), ('falar olhando', 72, (255, 255, 255)), ('pro lado', 72, (255, 255, 255))], 'tmp/pov.png')
topo([('a versão', 64, (255, 255, 255)), ('que vai pro ar:', 76, LM)], 'tmp/ar.png')

inp = ['-i', 'tmp/base.mp4', '-i', 'tmp/pov.png', '-i', 'tmp/ar.png']
fin0 = 999.0
chain = f"[0:v][1:v]overlay=0:0:enable='lt(t,{fin0:.2f})'[a0];[a0][2:v]overlay=0:0:enable='gte(t,{fin0:.2f})'[v0]"; last = 'v0'
for k, (a, b, c) in enumerate(caps):
    p = f'tmp/c{k}.png'; cap_png(c, p); inp += ['-i', p]; idx = len(inp)//2 - 1
    chain += f";[{last}][{idx}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[c{k}]"; last = f'c{k}'
# bipe nos cortes entre erros (não antes da versão limpa)
cortes = []
inp += ['-i', 'tmp/beep.wav'] * len(cortes)
nb = len(inp)//2 - len(cortes)
am = ''.join(f"[{nb+j}:a]adelay={int(c*1000)}|{int(c*1000)}[b{j}];" for j, c in enumerate(cortes))
am += '[0:a]anull[au]'
chain += ';' + am
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', chain, '-map', f'[{last}]', '-map', '[au]',
                '-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-maxrate', '6M', '-bufsize', '12M', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', 'teste-olhando-pro-lado.mp4'], check=True)
print('duracao', round(t0, 1), 'cortes', [round(c, 1) for c in cortes])
