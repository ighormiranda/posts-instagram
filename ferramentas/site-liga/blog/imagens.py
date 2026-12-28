#!/usr/bin/env python3
"""Cria as imagens leves do blog em liga-site/blog/img/ (rodar quando entrar artigo com herói novo).
{heroi}.webp: 960 px, para cartões e celular. {heroi}-og.jpg: 1200x630, para o link compartilhado."""
import json, pathlib, re
from PIL import Image, ImageOps
AQUI = pathlib.Path(__file__).resolve().parent
SITE = AQUI.parents[2] / 'liga-site'
sai = SITE / 'blog' / 'img'; sai.mkdir(parents=True, exist_ok=True)
for f in (AQUI / 'artigos').glob('*.html'):
    h = json.loads(re.match(r'<!--(\{.*?\})-->', f.read_text(), re.S).group(1))['heroi']
    im = Image.open(SITE / 'img' / f'{h}-lp.webp').convert('RGB')
    ImageOps.contain(im, (960, 960)).save(sai / f'{h}.webp', quality=72, method=6)
    ImageOps.fit(im, (1200, 630), centering=(1, .2)).save(sai / f'{h}-og.jpg', quality=82)
