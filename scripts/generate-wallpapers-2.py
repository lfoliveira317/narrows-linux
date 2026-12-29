#!/usr/bin/env python3
"""Narrows Linux wallpapers set 2 — Manitoba landscapes, abstract/generic."""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1920, 1080
OUT = "assets/wallpapers"
random.seed(7)

def font(size):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"]:
        try: return ImageFont.truetype(p, size)
        except Exception: pass
    return ImageFont.load_default()

def gradient(top, mid, bottom):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        c = tuple(int((top[i] + (mid[i]-top[i])*(t*2)) if t < .5 else (mid[i] + (bottom[i]-mid[i])*((t-.5)*2))) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    return img

def label(img, dark=False):
    d = ImageDraw.Draw(img); txt = "NARROWS LINUX"; f = font(30)
    tw = d.textlength(txt, font=f)
    d.text(((W-tw)/2, H-64), txt, font=f, fill=(30,40,50) if dark else (238,243,247))
    return img

def hills(d, base, color, amp=40, freq=340, phase=0):
    pts = [(0, H)]
    for x in range(0, W+80, 80):
        pts.append((x, base + math.sin(x/freq+phase)*amp))
    pts.append((W, H)); d.polygon(pts, fill=color)

def pines(d, base, color, n=90, hmax=150):
    for _ in range(n):
        x = random.uniform(0, W); h = random.uniform(50, hmax); w = h*.34
        y = base + random.uniform(-14, 26)
        d.polygon([(x-w/2, y), (x, y-h), (x+w/2, y)], fill=color)

def water_shimmer(d, y0, color, n=90):
    for _ in range(n):
        y = random.uniform(y0, H-70); x = random.uniform(0, W)
        ln = random.uniform(40, 260)
        d.line([(x, y), (x+ln, y)], fill=color, width=random.randint(2, 4))

# 4 — Lake Winnipeg dawn
img = gradient((52,74,140),(232,150,110),(70,110,140)); d = ImageDraw.Draw(img, "RGBA")
d.ellipse([W*.42,430,W*.42+300,730], fill=(255,222,160,240))
hills(d, 700, (44,72,96), 22, 420, 1)
d.rectangle([0,760,W,H], fill=(52,96,128)); water_shimmer(d, 780, (255,210,160,110))
label(img).save(f"{OUT}/narrows-lake-winnipeg-dawn.png")

# 5 — Interlake marsh
img = gradient((120,170,200),(210,225,205),(96,130,92)); d = ImageDraw.Draw(img, "RGBA")
d.ellipse([W*.78,90,W*.78+150,240], fill=(255,246,210,235))
hills(d, 640, (110,150,110), 26, 380, 2); hills(d, 760, (76,118,78), 30, 300, 4)
for _ in range(700):  # reeds
    x = random.uniform(0, W); y = random.uniform(800, H-40); h = random.uniform(50, 170)
    sway = random.uniform(-16, 16)
    d.line([(x, y), (x+sway, y-h)], fill=(52,92,58,210), width=3)
    d.ellipse([x+sway-4, y-h-16, x+sway+4, y-h+8], fill=(110,80,52,230))
label(img).save(f"{OUT}/narrows-interlake-marsh.png")

# 6 — Boreal winter
img = gradient((16,34,72),(90,130,175),(225,235,244)); d = ImageDraw.Draw(img, "RGBA")
for _ in range(500):
    x,y = random.uniform(0,W), random.uniform(0,760); r = random.uniform(1,3.4)
    d.ellipse([x-r,y-r,x+r,y+r], fill=(255,255,255,190))
hills(d, 760, (205,222,238), 34, 360, 1); pines(d, 830, (22,52,62), 110, 190)
hills(d, 950, (232,240,248), 20, 300, 3)
label(img, dark=True).save(f"{OUT}/narrows-boreal-winter.png")

# 7 — Golden prairie / wheat
img = gradient((70,110,180),(246,190,110),(196,140,62)); d = ImageDraw.Draw(img, "RGBA")
d.ellipse([W*.12,120,W*.12+190,310], fill=(255,236,180,245))
hills(d, 680, (214,164,82), 30, 460, 2); hills(d, 820, (186,132,58), 26, 380, 5)
for _ in range(900):  # wheat stalks
    x = random.uniform(0,W); y = random.uniform(880,H-30); h = random.uniform(60,180)
    d.line([(x,y),(x+random.uniform(-10,10),y-h)], fill=(232,184,96,220), width=3)
label(img).save(f"{OUT}/narrows-golden-prairie.png")

# 8 — Hudson Bay / Churchill ice
img = gradient((30,52,96),(150,180,205),(214,228,238)); d = ImageDraw.Draw(img, "RGBA")
hills(d, 620, (120,155,185), 18, 500, 0)
d.rectangle([0,680,W,H], fill=(196,216,232))
for _ in range(60):  # ice floes
    x,y = random.uniform(0,W), random.uniform(700,H-80); w,h = random.uniform(90,340), random.uniform(16,44)
    d.polygon([(x,y),(x+w*.3,y-h),(x+w,y-h*.4),(x+w*.8,y+h*.4),(x+w*.2,y+h*.5)], fill=(240,247,252,235))
label(img, dark=True).save(f"{OUT}/narrows-hudson-bay-ice.png")

# 9 — Shield granite lake, autumn
img = gradient((64,92,150),(238,170,110),(70,96,84)); d = ImageDraw.Draw(img, "RGBA")
hills(d, 600, (88,104,96), 54, 300, 1)
for _ in range(160):  # autumn trees
    x = random.uniform(0,W); y = random.uniform(600,790); r = random.uniform(16,44)
    col = random.choice([(214,120,52),(196,84,44),(226,164,66),(150,96,52)])
    d.ellipse([x-r,y-r,x+r,y+r], fill=col+(225,))
d.rectangle([0,800,W,H], fill=(58,96,112)); water_shimmer(d, 820, (240,190,140,100))
for _ in range(26):  # granite rocks
    x,y = random.uniform(0,W), random.uniform(790,900); w,h = random.uniform(70,220), random.uniform(24,60)
    d.polygon([(x,y),(x+w*.4,y-h),(x+w,y-h*.3),(x+w*.7,y+h*.4)], fill=(104,108,112,240))
label(img).save(f"{OUT}/narrows-shield-autumn.png")

print("wrote 6 wallpapers")
