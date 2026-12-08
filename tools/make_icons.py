#!/usr/bin/env python3
"""Icone della PWA dall'immagine «Donkey Level» dell'utente (il progetto si chiamava «Ciuchino Level» fino alla V1.3.2 e «Ciuchino Camper Level» il 5-6 dicembre 2026).

L'originale è un quadrato con gli angoli arrotondati su fondo nero (RGB, niente trasparenza).
 - icon-192.png / icon-512.png            («any»: l'immagine così com'è, angoli trasparenti)
 - icon-maskable-192.png / -512.png       («maskable»: a tutto campo, con l'immagine ridotta dentro la zona sicura
                                           e un fondo preso dall'immagine stessa, così la maschera di Android non taglia nulla)
 - favicon-64.png                         (piccola, incorporata nel file HTML)

Uso (facoltativo: le icone già pronte sono in src/assets/):
   python3 tools/make_icons.py CARTELLA_DI_USCITA [scala_maskable]
Servono Python 3, numpy, Pillow e scipy. Legge src/assets/originali/donkey-level-originale.png (oppure il file indicato nella
variabile d'ambiente CIUCHINO_IMMAGINE). Con l'immagine originale e Pillow 12 / numpy 2 / scipy 1.18 riproduce, byte per byte,
le cinque immagini di src/assets/ (verificato il 2026-12-02). Non serve per costruire l'app.
"""
import os
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

SRC = os.environ.get('CIUCHINO_IMMAGINE') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'assets', 'originali', 'donkey-level-originale.png')
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
ART_SCALE = float(sys.argv[2]) if len(sys.argv) > 2 else 0.74      # quanto occupa l'immagine nell'icona maskable

src = Image.open(SRC).convert('RGB')
W, H = src.size
a = np.asarray(src).astype(np.uint8)

# 1. Il nero fuori dall'angolo arrotondato: pixel quasi neri collegati al bordo dell'immagine.
dark = a.max(axis=2) <= 14
lab, n = ndi.label(dark)
edge_labels = set(np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))) - {0}
outside = np.isin(lab, list(edge_labels))
inside = ~outside
# 2. Via anche i pixel di bordo mescolati col nero (alone scuro), poi bordo morbido.
inside_er = ndi.binary_erosion(inside, iterations=2)
alpha = ndi.gaussian_filter(inside_er.astype(np.float32), 1.1)
alpha = np.clip((alpha - 0.05) / 0.9, 0, 1)

# 3. Fuori dalla forma i colori vengono prolungati da quelli del bordo (così ridimensionando non entra nero).
_, (iy, ix) = ndi.distance_transform_edt(~inside_er, return_indices=True)
filled = a[iy, ix]
art_rgb = Image.fromarray(filled, 'RGB')
art_a = Image.fromarray((alpha * 255).round().astype(np.uint8), 'L')


def art_rgba(size):
    rgb = art_rgb.resize((size, size), Image.LANCZOS)
    al = art_a.resize((size, size), Image.LANCZOS)
    im = rgb.convert('RGBA')
    im.putalpha(al)
    return im


def backdrop(size):
    # Fondo a tutto campo con i colori dell'immagine: cielo in alto, verde al centro, giallo del livello in basso.
    stops = [(0.0, (46, 150, 238)), (0.45, (92, 168, 90)), (0.75, (74, 140, 52)), (1.0, (235, 196, 40))]
    ys = np.linspace(0, 1, size)
    out = np.zeros((size, size, 3), np.uint8)
    for c in range(3):
        out[:, :, c] = np.interp(ys, [t[0] for t in stops], [t[1][c] for t in stops])[:, None]
    return Image.fromarray(out, 'RGB')


def maskable(size, scale=ART_SCALE):
    base = backdrop(size).convert('RGBA')
    inner = max(8, round(size * scale))
    art = art_rgba(inner)
    # ombra leggera sotto l'immagine, per staccarla dal fondo
    sh = Image.new('L', (size, size), 0)
    sh.paste(art.getchannel('A').point(lambda v: int(v * 0.38)), ((size - inner) // 2, (size - inner) // 2 + max(1, size // 90)))
    sh = sh.filter(ImageFilter.GaussianBlur(size * 0.012))
    base = Image.composite(Image.new('RGBA', (size, size), (10, 20, 12, 255)), base, sh)
    base.alpha_composite(art, ((size - inner) // 2, (size - inner) // 2))
    return base.convert('RGB')


def save(im, name, **kw):
    path = f'{OUT}/{name}'
    im.save(path, optimize=True, **kw)
    import os
    print(f'{name:26s} {im.size[0]}x{im.size[1]} {im.mode:5s} {os.path.getsize(path):>8,d} byte')


save(art_rgba(512), 'icon-512.png')
save(art_rgba(192), 'icon-192.png')
save(maskable(512), 'icon-maskable-512.png')
save(maskable(192), 'icon-maskable-192.png')
save(art_rgba(64), 'favicon-64.png')
