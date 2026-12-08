#!/usr/bin/env python3
"""Donkey Level V1.3.3: prepara l'immagine dell'asino del popup per iPhone e iPad.

Parte dall'originale (src/assets/originali/ciuchino-sceglie-android-originale.png, 1243×1265, con sfondo trasparente, circa 2,5 MB)
e scrive src/assets/ciuchino-android.webp: 720 px di larghezza, WebP con trasparenza, circa 110 KB. È questo il file che la build
incorpora in index.html (segnaposto __DONKEY_B64__): l'originale sarebbe troppo pesante da scaricare ad ogni apertura dell'app.

    python3 tools/make_donkey.py        (serve Pillow con il supporto WebP)
"""
import os
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SRC = os.path.join(ROOT, 'src', 'assets', 'originali', 'ciuchino-sceglie-android-originale.png')
OUT = os.path.join(ROOT, 'src', 'assets', 'ciuchino-android.webp')
W = 720                                     # il CSS e l'HTML (width/height 720×733, rapporto 720/733) dipendono da queste misure

im = Image.open(SRC).convert('RGBA')
H = round(im.size[1] * W / im.size[0])
im = im.resize((W, H), Image.LANCZOS)
im.save(OUT, 'WEBP', quality=75, alpha_quality=80, method=6)
print('scritto %s: %dx%d, %d byte' % (os.path.relpath(OUT, ROOT), W, H, os.path.getsize(OUT)))
assert (W, H) == (720, 733), 'le misure nell\'HTML e nel CSS sono 720×733'
