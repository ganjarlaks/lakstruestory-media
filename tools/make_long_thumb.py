#!/usr/bin/env python3
"""LTS long thumbnail (1920x1080). Template fixed; only photo/crop/text change.
Usage: make_long_thumb.py PHOTO OUT --name "Bill|Cosby" --hook "America's [Dad]|[On Trial]" --crop x0,y0,x1,y1
 --name: lines split by |  (white Poppins Bold)   --hook: lines split by |, words in [brackets] are yellow #FFD400
 --crop: pixel box in the source (should be ~square, face centred); default = whole photo, centre-cropped square
 --fade fade width px (default 460), --x0 photo left edge (default 840), --gamma (default 0.68), --contrast (default 1.18)
"""
import argparse, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
FD = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
Y = (255, 212, 0); WH = (255, 255, 255); W, H = 1920, 1080
ap = argparse.ArgumentParser()
ap.add_argument('photo'); ap.add_argument('out')
ap.add_argument('--name', required=True); ap.add_argument('--hook', required=True)
ap.add_argument('--crop'); ap.add_argument('--x0', type=int, default=840)
ap.add_argument('--gamma', type=float, default=0.68); ap.add_argument('--contrast', type=float, default=1.18)
ap.add_argument('--fade', type=float, default=460.0)
ap.add_argument('--name-size', type=int, default=206); ap.add_argument('--hook-size', type=int, default=92)
a = ap.parse_args()
src = ImageOps.exif_transpose(Image.open(a.photo)).convert('L')
if a.crop: box = tuple(int(v) for v in a.crop.split(','))
else:
    s = min(src.size); box = ((src.width-s)//2, 0, (src.width-s)//2+s, s)
ph = src.crop(box)
ph = ph.resize((round(ph.width*H/ph.height), H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=3, percent=90, threshold=2))
ph = ImageOps.autocontrast(ph, cutoff=0.3)
ph = ph.point(lambda v: int(255*((v/255.0)**a.gamma))); ph = ImageEnhance.Contrast(ph).enhance(a.contrast)
im = Image.new('RGB', (W, H), (0, 0, 0)); im.paste(Image.merge('RGB', (ph, ph, ph)), (a.x0, 0))
arr = np.asarray(im).astype(np.float32)
arr *= (np.clip((np.arange(W)-a.x0)/a.fade, 0, 1)**1.2)[None, :, None]
im = Image.fromarray(arr.astype(np.uint8)); d = ImageDraw.Draw(im)
f1 = ImageFont.truetype(FD, 60); fn = ImageFont.truetype(FD, a.name_size); fh = ImageFont.truetype(FD, a.hook_size)
d.text((100, 165), 'A TRUE STORY', font=f1, fill=Y, anchor='ls'); w = d.textlength('A TRUE STORY', font=f1); d.rectangle((100, 178, 100+w, 186), fill=Y)
nl = a.name.split('|'); y = 470 if len(nl) == 2 else 470
for t in nl: d.text((100, y), t, font=fn, fill=WH, anchor='ls'); y += 220
hl = a.hook.split('|'); y = 845
for line in hl:
    x = 100
    for tok in re.findall(r'\[[^\]]*\]|[^\[]+', line):
        yel = tok.startswith('['); t = tok[1:-1] if yel else tok
        d.text((x, y), t, font=fh, fill=Y if yel else WH, anchor='ls'); x += d.textlength(t, font=fh)
    y += 110
im.save(a.out, quality=94); print(a.out)
