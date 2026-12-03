#!/usr/bin/env python3
"""Máscara de vegetación densa (bosque y matorral alto) a partir de la imagen satelital de Esri, para revisar el diseño
de parcelas en el escritorio. Es una ayuda de revisión: un píxel cuenta como vegetación densa si es oscuro (brillo
medio < 50) y más verde que rojo, después de suavizar 3 × 3. Calibrada con parches de bosque conocidos (brillo 25 a 35)
frente a pajonal y siembras (65 a 100). No reemplaza el reconocimiento en campo.

Uso: python3 generadores/mascara_bosque.py [zoom=16]
Lee los predios de diseno/parcelas-diseno.geojson y escribe diseno/bosque-mascara.json (bits en base64, fila por fila
desde el noroeste), que usa generadores/diseno_parcelas.mjs.
"""
import base64, io, json, math, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Z = int(sys.argv[1]) if len(sys.argv) > 1 else 16
URL = 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}'


def a_teselas(lon, lat, z):
    n = 2 ** z
    r = math.radians(lat)
    return (lon + 180) / 360 * n, (1 - math.log(math.tan(r) + 1 / math.cos(r)) / math.pi) / 2 * n


def a_lonlat(x, y, z):
    n = 2 ** z
    return x / n * 360 - 180, math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / n))))


def tesela(xy):
    x, y = xy
    with urllib.request.urlopen(URL.format(z=Z, x=x, y=y), timeout=30) as r:
        return Image.open(io.BytesIO(r.read())).convert('RGB')


geo = json.load(open(os.path.join(RAIZ, 'diseno', 'parcelas-diseno.geojson')))
pts = [c for f in geo['features'] if f['properties']['tipo'] == 'predio' for c in f['geometry']['coordinates'][0]]
lon0, lon1 = min(p[0] for p in pts) - 0.001, max(p[0] for p in pts) + 0.001
lat0, lat1 = min(p[1] for p in pts) - 0.001, max(p[1] for p in pts) + 0.001
x0, y0 = a_teselas(lon0, lat1, Z)
x1, y1 = a_teselas(lon1, lat0, Z)
tx0, ty0, tx1, ty1 = int(x0), int(y0), int(x1), int(y1)
pares = [(x, y) for y in range(ty0, ty1 + 1) for x in range(tx0, tx1 + 1)]
im = Image.new('RGB', ((tx1 - tx0 + 1) * 256, (ty1 - ty0 + 1) * 256))
with ThreadPoolExecutor(8) as ex:
    for (x, y), t in zip(pares, ex.map(tesela, pares)):
        im.paste(t, ((x - tx0) * 256, (y - ty0) * 256))

a = np.asarray(im, dtype=float)
k = np.ones((3, 3)) / 9
pad = np.pad(a, ((1, 1), (1, 1), (0, 0)), mode='edge')
suave = sum(pad[i:i + a.shape[0], j:j + a.shape[1]] * k[i, j] for i in range(3) for j in range(3))
R, G = suave[..., 0], suave[..., 1]
densa = (suave.mean(-1) < 50) & (G >= R)

bits = np.packbits(densa.astype(np.uint8), axis=None)
oeste, norte = a_lonlat(tx0, ty0, Z)
este, sur = a_lonlat(tx1 + 1, ty1 + 1, Z)
salida = {
    'descripcion': 'Vegetación densa estimada (brillo < 50 y verde >= rojo, suavizado 3 × 3) sobre la imagen de Esri World Imagery. Ayuda de revisión de escritorio.',
    'zoom': Z, 'ancho': int(densa.shape[1]), 'alto': int(densa.shape[0]),
    'mercator': {'x0': tx0, 'y0': ty0},  # píxel (i, j) = tesela x0 + i/256, y0 + j/256 en proyección web Mercator
    'limites': {'oeste': oeste, 'este': este, 'norte': norte, 'sur': sur},
    'bits': base64.b64encode(bits.tobytes()).decode(),
}
json.dump(salida, open(os.path.join(RAIZ, 'diseno', 'bosque-mascara.json'), 'w'))
print(f'máscara {densa.shape[1]} × {densa.shape[0]} px (z{Z}), vegetación densa {densa.mean() * 100:.1f} % del recuadro')
