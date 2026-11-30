#!/usr/bin/env python3
"""Стискає картинки в папці images/ (до 1600 px по довшій стороні, jpg якість 82).
Запуск:  pip install pillow   потім   python3 tools/optimize_images.py
Оригінали лишаються в images/_originals/ (цю папку не потрібно вантажити на GitHub)."""
import os, shutil, sys
from PIL import Image
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'images')
orig = os.path.join(d, '_originals'); os.makedirs(orig, exist_ok=True)
for f in sorted(os.listdir(d)):
    p = os.path.join(d, f)
    if not os.path.isfile(p) or not f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')): continue
    name = os.path.splitext(f)[0].lower()
    shutil.copy2(p, os.path.join(orig, f))
    im = Image.open(p).convert('RGB'); im.thumbnail((1600, 1600))
    out = os.path.join(d, name + '.jpg'); im.save(out, 'JPEG', quality=82, optimize=True)
    if os.path.abspath(out) != os.path.abspath(p): os.remove(p)
    print('ok', f, '->', name + '.jpg', os.path.getsize(out) // 1024, 'KB')
