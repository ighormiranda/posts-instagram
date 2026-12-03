"""Story 03/12 09h00: complete a frase + foguete animado (pedido do Ighor: GIF que representa o Instagram dele em 2027)."""
import os, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont
FN = '/home/claude/posts-instagram/ferramentas/fonts/'
F = lambda n, s: ImageFont.truetype(FN + n + '.ttf', s)
W, H, FPS, SEG = 1080, 1920, 30, 8
LM, VD, BR = (154, 224, 76), (30, 130, 42), (248, 248, 244)
random.seed(7)
estrelas = [(random.uniform(0, W), random.uniform(0, H), random.uniform(1.5, 4.5)) for _ in range(90)]
fundo = Image.new('RGB', (W, H))
d0 = ImageDraw.Draw(fundo)
for y in range(H):
    t = y / H
    d0.line([(0, y), (W, y)], fill=(int(8 + 14 * (1 - t)), int(40 + 30 * (1 - t)), int(18 + 10 * (1 - t))))
def foguete(d, cx, cy, k):
    # chama (pisca)
    fl = 150 + 40 * math.sin(k * 1.3) + random.uniform(-15, 15)
    d.polygon([(cx - 46, cy + 150), (cx + 46, cy + 150), (cx, cy + 150 + fl)], fill=(255, 140, 40))
    d.polygon([(cx - 26, cy + 150), (cx + 26, cy + 150), (cx, cy + 150 + fl * 0.6)], fill=(255, 225, 90))
    # aletas
    d.polygon([(cx - 70, cy + 60), (cx - 150, cy + 170), (cx - 70, cy + 150)], fill=VD)
    d.polygon([(cx + 70, cy + 60), (cx + 150, cy + 170), (cx + 70, cy + 150)], fill=VD)
    # corpo
    d.rounded_rectangle((cx - 72, cy - 120, cx + 72, cy + 155), 40, fill=BR)
    d.pieslice((cx - 72, cy - 260, cx + 72, cy - 10), 180, 360, fill=LM)
    d.rectangle((cx - 72, cy - 136, cx + 72, cy - 118), fill=LM)
    # janela
    d.ellipse((cx - 38, cy - 70, cx + 38, cy + 6), fill=VD)
    d.ellipse((cx - 26, cy - 58, cx + 26, cy - 6), fill=(120, 200, 230))
    d.rectangle((cx - 72, cy + 100, cx + 72, cy + 116), fill=VD)
def texto_central(d, y, txt, f, cor):
    w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=cor)
os.makedirs('frames', exist_ok=True)
for k in range(FPS * SEG):
    t = k / FPS
    im = fundo.copy(); d = ImageDraw.Draw(im)
    for (x, y, r) in estrelas:
        yy = (y + t * 900 * r / 3) % H
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=(200, 230, 190))
        if r > 3.5: d.line([(x, yy - 40), (x, yy)], fill=(120, 170, 110), width=2)
    entrada = min(1, t / 1.2)
    cy = int(1120 + (1 - (1 - entrada) ** 3) * -180 + (1 - entrada) * 700 + 14 * math.sin(t * 6))
    cx = int(W / 2 + 6 * math.sin(t * 17))
    foguete(d, cx, cy, k)
    d.text((90, 360), 'QUINTA: COMPLETE A FRASE', font=F('mono500', 34), fill=LM)
    y = 420
    for l in ['Em 2027, o Instagram', 'do meu negócio vai...']:
        d.text((90, y), l, font=F('pjs800', 82), fill=BR); y += 98
    d.rectangle((90, y + 24, 400, y + 30), fill=LM)
    if t > 1.25: texto_central(d, 1350, 'O meu já tá indo assim.', F('pjs800', 52), BR)
    if t > 1.25: texto_central(d, 1422, 'E o seu? Responde com um GIF.', F('pjs500', 46), LM)
    im.save(f'frames/{k:04d}.jpg', quality=90)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', 'frames/%04d.jpg', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
                '-shortest', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '22', '-c:a', 'aac', '-movflags', '+faststart', 'story-2026-12-03-foguete.mp4'], check=True)
