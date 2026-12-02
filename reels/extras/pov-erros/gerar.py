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
    (A+'13614b69-IMG_4547.mov', 0.0, 3.4, [(0.0, 2.3, 'Primo Rico, *3.*')]),
    (A+'252dd150-IMG_4548.mov', 0.0, 4.9, [(0.05, 2.3, 'Primo Rico, 3.'), (2.9, 4.5, 'Hormozi, *3.*')]),
    (L+'IMG_4633.mov', 0.8, 5.3, [(1.04, 1.84, 'Horário,'), (1.84, 3.12, 'endereço,'), (3.12, 4.4, '*preço, o…*')]),
    (L+'IMG_4637.mov', 0.2, 8.4, [(0.38, 2.7, 'Ela não pode entregar o diagnóstico em um…'), (2.7, 3.98, '*Não sei*'),
                                  (3.98, 7.0, 'se o diagnóstico já tem sido gerado pela própria'), (7.0, 8.3, '*doutora, doutor, tá?*')]),
    (L+'IMG_4643.mov', 0.2, 3.9, [(0.38, 2.14, 'Sem essas três *respostas.*')]),
    (U+'IMG_4558.mov', 71.2, 82.2, [(71.31, 74.4, 'Se você quer *saber* isso também,'), (74.4, 77.47, 'se você quer *aprender* isso também, me segue que eu te ensino.'),
                                    (77.61, 81.77, 'Se você quer aprender isso também, *me segue aqui.*')]),
    (L+'IMG_4646.mov', 0.1, 3.0, [(0.33, 2.73, 'Improviso na saúde *é risco.*')]),
]
FINAL = len(PECAS) - 1   # a versão limpa, que "vai pro ar"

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

topo([('POV:', 64, LM), ('"mas você fala', 76, (255, 255, 255)), ('muito bem"', 76, (255, 255, 255))], 'tmp/pov.png')
topo([('a versão', 64, (255, 255, 255)), ('que vai pro ar:', 76, LM)], 'tmp/ar.png')

inp = ['-i', 'tmp/base.mp4', '-i', 'tmp/pov.png', '-i', 'tmp/ar.png']
fin0 = spans[FINAL][0]
chain = f"[0:v][1:v]overlay=0:0:enable='lt(t,{fin0:.2f})'[a0];[a0][2:v]overlay=0:0:enable='gte(t,{fin0:.2f})'[v0]"; last = 'v0'
for k, (a, b, c) in enumerate(caps):
    p = f'tmp/c{k}.png'; cap_png(c, p); inp += ['-i', p]; idx = len(inp)//2 - 1
    chain += f";[{last}][{idx}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[c{k}]"; last = f'c{k}'
# bipe nos cortes entre erros (não antes da versão limpa)
cortes = [spans[i][1] - 0.07 for i in range(FINAL)]
inp += ['-i', 'tmp/beep.wav'] * len(cortes)
nb = len(inp)//2 - len(cortes)
am = ''.join(f"[{nb+j}:a]adelay={int(c*1000)}|{int(c*1000)}[b{j}];" for j, c in enumerate(cortes))
am += '[0:a]' + ''.join(f'[b{j}]' for j in range(len(cortes))) + f'amix=inputs={len(cortes)+1}:normalize=0[au]'
chain += ';' + am
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', chain, '-map', f'[{last}]', '-map', '[au]',
                '-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-maxrate', '6M', '-bufsize', '12M', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', 'pov-mas-voce-fala-muito-bem.mp4'], check=True)
print('duracao', round(t0, 1), 'cortes', [round(c, 1) for c in cortes])
