#!/usr/bin/env python3
"""Recorta del plano completo (figuras/plano-nucleos.png) los paneles que usan los instructivos:
figuras/plano-hectarea.png (panel A) y figuras/plano-parcela.png (panel C).

Uso: python3 generadores/recortar_plano.py
Los límites están en fracciones de la altura del plano; si cambia su composición, se ajustan aquí.
"""
import os

from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(RAIZ, 'figuras')
PANELES = {'plano-hectarea.png': (0.0497, 0.3279), 'plano-parcela.png': (0.5803, 0.8148)}

plano = Image.open(os.path.join(FIG, 'plano-nucleos.png'))
ancho, alto = plano.size
for nombre, (desde, hasta) in PANELES.items():
    plano.crop((0, round(desde * alto), ancho, round(hasta * alto))).save(os.path.join(FIG, nombre))
    print(nombre)
