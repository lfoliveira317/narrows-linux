#!/usr/bin/env python3
"""Generate placeholder wallpapers (abstract northern landscapes).

Deliberately generic: no Nation-specific art, symbols, or names.
The pilot Nation replaces these with its own art.
"""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1920, 1080
OUT = "assets/wallpapers"
random.seed(42)

def font(size):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"]:
        try: return ImageFont.truetype(p, size)
        except Exception: pass
    return ImageFont.load_default()

def gradient(top, bottom):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bottom[i]-top[i])*t) for i in range(3)))
    return img

def stars(d, n=350, ymax=650):
    for _ in range(n):
        x, y = random.uniform(0, W), random.uniform(0, ymax)
        r = random.uniform(0.6, 2.2); b = random.randint(120, 255)
        d.ellipse([x-r, y-r, x+r, y+r], fill=(b, b, min(255, b+20)))

def treeline(d, base, color, amp=26, tree_h=(46, 120)):
    pts = [(0, H)]
    x = 0
    while x < W:
        pts.append((x, base + math.sin(x/210.0)*amp + random.uniform(-8, 8)))
        x += 60
    pts += [(W, H)]
    d.polygon(pts, fill=color)
    x = 10
    while x < W:
        h = random.uniform(*tree_h); w = h*0.34
        y = base + math.sin(x/210.0)*amp
        d.polygon([(x-w/2, y+14), (x, y-h), (x+w/2, y+14)], fill=color)
        x += random.uniform(26, 64)

def label(img):
    d = ImageDraw.Draw(img)
    txt = "NARROWS LINUX"
    f = font(30)
    tw = d.textlength(txt, font=f)
    d.text(((W-tw)/2, H-64), txt, font=f, fill=(235, 240, 245))
    return img

# 1 — Northern lights over boreal forest
img = gradient((6, 18, 42), (16, 54, 72)); d = ImageDraw.Draw(img, "RGBA")
stars(d)
for band, col in [(0, (70, 255, 170, 70)), (90, (60, 200, 255, 55)), (180, (150, 110, 255, 42))]:
    pts = []
    for x in range(0, W+80, 80):
        pts.append((x, 150+band + math.sin(x/330.0+band)*95))
    for x in range(W, -80, -80):
        pts.append((x, 300+band + math.sin(x/330.0+band)*95))
    d.polygon(pts, fill=col)
img = img.filter(ImageFilter.GaussianBlur(18)); d = ImageDraw.Draw(img)
treeline(d, 880, (8, 26, 30)); treeline(d, 960, (4, 16, 20), amp=16)
label(img).save(f"{OUT}/narrows-northern-lights.png")

# 2 — Prairie sunrise
img = gradient((38, 52, 110), (244, 164, 92)); d = ImageDraw.Draw(img, "RGBA")
d.ellipse([W*0.62, 470, W*0.62+260, 730], fill=(255, 214, 140, 235))
for i, col in enumerate([(120, 96, 84), (92, 78, 66), (64, 58, 48)]):
    base = 740 + i*95; pts = [(0, H)]
    for x in range(0, W+80, 80):
        pts.append((x, base + math.sin(x/(300.0+i*90)+i)*34))
    pts.append((W, H)); d.polygon(pts, fill=col)
label(img).save(f"{OUT}/narrows-prairie-sunrise.png")

# 3 — River dusk
img = gradient((20, 34, 66), (96, 74, 96)); d = ImageDraw.Draw(img, "RGBA")
stars(d, 180, 420)
d.ellipse([W*0.76, 110, W*0.76+120, 230], fill=(240, 242, 235, 255))
treeline(d, 700, (16, 36, 44))
for i in range(46):  # river reflections
    y = 880 + i*4.2; x = W*0.30 + math.sin(i/5.0)*130 + random.uniform(-90, 90)
    ln = random.uniform(50, 240)
    d.line([(x, y), (x+ln, y)], fill=(190, 205, 225, 90), width=3)
label(img).save(f"{OUT}/narrows-river-dusk.png")
print("wrote 3 wallpapers to", OUT)
