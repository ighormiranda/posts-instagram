#!/usr/bin/env python3
"""Cria as versões leves das artes em liga-site/img (celular, cards e avatares).

  <id>-m.webp   640 px: abertura e história no celular (vem de -lpm)
  <id>-s.webp   440 px: cards (vem de -lpm)
  <id>-av.webp  200 px: avatares redondos (vem de -ret)
Em superagentes-site/img: <id>-m.webp (400 px) e <id>-av.webp (200 px).
"""
import pathlib
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

IMG = pathlib.Path(__file__).resolve().parents[2] / 'liga-site' / 'img'


def leve(origem, sufixo, largura, q):
    i = Image.open(origem)
    if i.width > largura:
        i = i.resize((largura, round(i.height * largura / i.width)), Image.LANCZOS)
    base = origem.stem.removesuffix('-lpm').removesuffix('-ret')
    destino = origem.with_name(base + sufixo + '.webp')
    i.save(destino, 'WEBP', quality=q, method=6)
    return destino.stat().st_size


jobs = [(p, '-m', 640, 60) for p in IMG.glob('*-lpm.webp')] + [(p, '-s', 440, 68) for p in IMG.glob('*-lpm.webp')] + [(p, '-av', 200, 74) for p in IMG.glob('*-ret.webp')]
SUP = IMG.parents[1] / 'superagentes-site' / 'img'
jobs += [(p, '-av', 200, 74) for p in SUP.glob('*-ret.webp')]
jobs += [(p, '-m', 400, 72) for p in SUP.glob('*.webp') if Image.open(p).size[0] == 640]
with ThreadPoolExecutor(4) as x:
    t = list(x.map(lambda j: leve(*j), jobs))
print(len(t), 'imagens,', sum(t) // 1024, 'KB')
