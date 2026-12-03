#!/usr/bin/env python3
"""Ferramentas para reaproveitar figuras do material (precisa do Pillow: pip install pillow).

  python figuras.py aparar   entrada.png saida.png [folga]
      Corta as bordas brancas e deixa uma folga uniforme (padrão 8 px).

  python figuras.py paineis  entrada.png pasta/ [prefixo]
      Acha painéis separados por faixas brancas (grades do matplotlib) e salva cada um,
      com nome prefixo_linha_coluna.png. Confira os recortes: títulos colados ao painel
      podem vir junto.

  python figuras.py grade    entrada.png x0 y0 x1 y1 nx ny saida.png
      Para mapas de cor (imshow, heatmap): lê o centro de cada célula da caixa (x0,y0)-(x1,y1)
      e salva uma imagem de nx por ny pixels, um por célula. No slide, mostre com
      image-rendering: pixelated: fica nítida em qualquer tamanho.
"""
import sys
from pathlib import Path

def _img(p):
    from PIL import Image
    return Image.open(p).convert("RGB")

def _fundo(im, lim=245):
    import itertools
    px = im.load(); w, h = im.size
    return lambda x, y: all(v >= lim for v in px[x, y])

def aparar(ent, sai, folga=8):
    from PIL import Image, ImageChops
    im = _img(ent)
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L").point(lambda v: 255 if v > 10 else 0).getbbox()
    if not bb:
        sys.exit("Imagem toda branca.")
    c = im.crop(bb)
    out = Image.new("RGB", (c.width + 2 * folga, c.height + 2 * folga), "white"); out.paste(c, (folga, folga)); out.save(sai)
    print(f"{sai}: {out.size[0]}x{out.size[1]}")

def _faixas(vals, minimo):
    """intervalos de índices não brancos separados por pelo menos `minimo` brancos"""
    out, ini, br = [], None, 0
    for i, ocupado in enumerate(vals + [False] * minimo):
        if ocupado:
            if ini is None: ini = i
            br = 0
        elif ini is not None:
            br += 1
            if br >= minimo:
                out.append((ini, i - br + 1)); ini = None
    return out

def paineis(ent, pasta, prefixo="painel"):
    from PIL import ImageChops, Image
    im = _img(ent); g = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 12 else 0)
    w, h = im.size; px = g.load()
    linhas = _faixas([any(px[x, y] for x in range(0, w, 2)) for y in range(h)], 12)
    Path(pasta).mkdir(parents=True, exist_ok=True); n = 0
    for a, (y0, y1) in enumerate(linhas):
        cols = _faixas([any(px[x, y] for y in range(y0, y1, 2)) for x in range(w)], 12)
        for b, (x0, x1) in enumerate(cols):
            if (x1 - x0) * (y1 - y0) < 900: continue
            im.crop((max(0, x0 - 6), max(0, y0 - 6), min(w, x1 + 6), min(h, y1 + 6))).save(Path(pasta) / f"{prefixo}_{a}_{b}.png"); n += 1
    print(f"{n} painéis salvos em {pasta}")

def grade(ent, x0, y0, x1, y1, nx, ny, sai):
    from PIL import Image
    im = _img(ent); px = im.load(); out = Image.new("RGB", (nx, ny)); po = out.load()
    for j in range(ny):
        for i in range(nx):
            x = x0 + (i + .5) * (x1 - x0) / nx; y = y0 + (j + .5) * (y1 - y0) / ny
            po[i, j] = px[int(x), int(y)]
    out.save(sai); print(f"{sai}: {nx}x{ny} células")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    try:
        if a[0] == "aparar": aparar(a[1], a[2], int(a[3]) if len(a) > 3 else 8)
        elif a[0] == "paineis": paineis(a[1], a[2], a[3] if len(a) > 3 else "painel")
        elif a[0] == "grade": grade(a[1], *map(float, a[2:6]), int(a[6]), int(a[7]), a[8])
        else: sys.exit(__doc__)
    except ImportError:
        sys.exit("Precisa do Pillow: pip install pillow")
