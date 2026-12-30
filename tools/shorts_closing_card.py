"""Standard Shorts closing card (owner template, 30 Dec 2026).
ONE card: video title (white DejaVu Serif Bold 76, wrapped to 940 px, 2 lines, yellow underline),
LTS laurel logo (channel avatar, circle 260 px), and 'Watch the full video at our channel'.
Replaces the old separate 2.0 s silent title card. Usage: python3 tools/shorts_closing_card.py "Title" out.png
Card is held 3.4 s with the voiced line; music bed continues."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
AVATAR = os.path.join(HERE, '..', 'assets', 'shorts_v5', 'channel_avatar.jpg')
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'

def wrap(d, text, f, mw):
    lines = []; c = ''
    for w in text.split():
        x = (c + ' ' + w).strip()
        if d.textlength(x, font=f) <= mw: c = x
        else: lines.append(c); c = w
    lines.append(c); return lines

def closing_card(title, out):
    W, H = 1080, 1920
    im = Image.new('RGB', (W, H), 0); d = ImageDraw.Draw(im)
    tf = ImageFont.truetype(SERIF, 76)
    y = 420
    for ln in wrap(d, title, tf, 940):
        d.text((540, y), ln, font=tf, fill=(255, 255, 255), anchor='mt'); y += 92
    d.rectangle((460, y + 30, 620, y + 38), fill=(255, 210, 0))
    av = Image.open(AVATAR).convert('RGB').resize((260, 260))
    m = Image.new('L', (260, 260), 0); ImageDraw.Draw(m).ellipse((0, 0, 259, 259), fill=255)
    im.paste(av, (410, 1130), m)
    d.text((540, 1430), 'Watch the full video at our channel', font=ImageFont.truetype(SERIF, 44), fill=(255, 255, 255), anchor='mt')
    im.save(out)

if __name__ == '__main__':
    closing_card(sys.argv[1], sys.argv[2])
