#!/usr/bin/env python3
"""Narrows Linux wallpapers set 3 — Manitoba First Nation communities.

Land-based tradition scenes per language group/region, generic silhouettes.
No sacred imagery, no imitation of any Nation's art style; a pilot Nation's
own artists replace these for its edition.
"""
import math, random
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
OUT = "assets/wallpapers"
random.seed(11)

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

def label(img, text, dark=False):
    d = ImageDraw.Draw(img); f = font(30)
    tw = d.textlength(text, font=f)
    d.text(((W-tw)/2, H-64), text, font=f, fill=(30,40,50) if dark else (238,243,247))
    return img

def hills(d, base, color, amp=36, freq=360, phase=0):
    pts = [(0, H)]
    for x in range(0, W+80, 80):
        pts.append((x, base + math.sin(x/freq+phase)*amp))
    pts.append((W, H)); d.polygon(pts, fill=color)

def pines(d, base, color, n=90, hmax=170):
    for _ in range(n):
        x = random.uniform(0, W); h = random.uniform(50, hmax); w = h*.34
        y = base + random.uniform(-12, 24)
        d.polygon([(x-w/2, y), (x, y-h), (x+w/2, y)], fill=color)

def reeds(d, y0, color, n=500):
    for _ in range(n):
        x = random.uniform(0, W); y = random.uniform(y0, H-60); h = random.uniform(60, 200)
        d.line([(x, y), (x+random.uniform(-14,14), y-h)], fill=color, width=3)

def canoe(d, cx, cy, s=1.0, color=(18,26,34)):
    # hull
    d.polygon([(cx-260*s, cy), (cx-190*s, cy+52*s), (cx+190*s, cy+52*s), (cx+260*s, cy),
               (cx+180*s, cy+14*s), (cx-180*s, cy+14*s)], fill=color)
    # two paddlers (simple silhouettes)
    for dx, flip in [(-120, 1), (110, 1)]:
        x = cx + dx*s
        d.ellipse([x-20*s, cy-118*s, x+20*s, cy-78*s], fill=color)
        d.polygon([(x-26*s, cy), (x-14*s, cy-82*s), (x+20*s, cy-82*s), (x+30*s, cy)], fill=color)
        d.line([(x+16*s, cy-70*s), (x+86*s, cy+38*s)], fill=color, width=max(3,int(9*s)))
        d.polygon([(x+86*s, cy+38*s), (x+112*s, cy+66*s), (x+72*s, cy+70*s)], fill=color)

def geese(d, n=14, color=(24,34,44)):
    for i in range(n):
        # V formation
        row = i // 2; side = 1 if i % 2 else -1
        x = W*0.5 + side*row*86; y = 210 + row*44
        s = random.uniform(22, 30)
        d.line([(x-s, y), (x, y-s*.45), (x+s, y)], fill=color, width=5)

def buffalo(d, cx, cy, s=1.0, color=(34,28,24)):
    d.ellipse([cx-190*s, cy-120*s, cx+150*s, cy+30*s], fill=color)          # body
    d.ellipse([cx-250*s, cy-150*s, cx-90*s, cy+20*s], fill=color)           # hump/shoulder
    d.ellipse([cx-300*s, cy-96*s, cx-190*s, cy+34*s], fill=color)           # head
    d.polygon([(cx-268*s, cy-96*s), (cx-236*s, cy-132*s), (cx-224*s, cy-92*s)], fill=color)  # horn hint
    for dx in (-190, -120, 60, 130):
        d.rectangle([cx+dx*s, cy, cx+(dx+30)*s, cy+150*s], fill=color)
    d.line([(cx+148*s, cy-90*s), (cx+178*s, cy+70*s)], fill=color, width=max(3,int(10*s)))

def caribou(d, cx, cy, s=1.0, color=(30,34,40)):
    d.ellipse([cx-180*s, cy-110*s, cx+170*s, cy+10*s], fill=color)
    d.polygon([(cx-170*s, cy-80*s), (cx-250*s, cy-190*s), (cx-200*s, cy-200*s), (cx-110*s, cy-100*s)], fill=color)
    d.ellipse([cx-300*s, cy-225*s, cx-195*s, cy-165*s], fill=color)
    for a in (-1, 1):  # antlers
        bx, by = cx-250*s, cy-215*s
        d.line([(bx, by), (bx+a*40*s, by-130*s)], fill=color, width=max(3,int(8*s)))
        for t in (0.35, 0.6, 0.85):
            px, py = bx+a*40*s*t, by-130*s*t
            d.line([(px, py), (px+a*46*s, py-34*s)], fill=color, width=max(2,int(6*s)))
    for dx in (-140, -80, 90, 145):
        d.rectangle([cx+dx*s, cy-10*s, cx+(dx+24)*s, cy+170*s], fill=color)

# 1 — Anishinaabe (Ojibwe), south & east: wild rice harvest by canoe
img = gradient((58,84,140),(240,172,110),(74,116,104)); d = ImageDraw.Draw(img, "RGBA")
d.ellipse([W*.68,120,W*.68+190,310], fill=(255,230,175,245))
hills(d, 620, (70,104,88), 24, 420, 1); pines(d, 660, (34,66,58), 60, 130)
d.rectangle([0,700,W,H], fill=(66,112,112))
reeds(d, 760, (58,104,66,215), 650)
canoe(d, W*0.46, 800, 1.05)
label(img, "NARROWS LINUX  ·  ANISHINAABE").save(f"{OUT}/narrows-community-anishinaabe.png")

# 2 — Nehetho / Ininew (Cree), north: ice fishing under northern lights
img = gradient((8,20,48),(28,72,96),(214,230,242)); d = ImageDraw.Draw(img, "RGBA")
for _ in range(320):
    x,y = random.uniform(0,W), random.uniform(0,560); r = random.uniform(.7,2.4)
    d.ellipse([x-r,y-r,x+r,y+r], fill=(255,255,255,200))
for band, col in [(0,(70,255,170,64)),(80,(60,200,255,48))]:
    pts = [(x, 140+band+math.sin(x/330.0+band)*80) for x in range(0,W+80,80)]
    pts += [(x, 270+band+math.sin(x/330.0+band)*80) for x in range(W,-80,-80)]
    d.polygon(pts, fill=col)
pines(d, 720, (10,34,44), 110, 180); hills(d, 760, (220,234,246), 22, 380, 2)
# ice fishing: hole, line, seated figure, sled
d.ellipse([W*.44,880,W*.44+260,930], fill=(120,170,205))
x = W*.44+40
d.ellipse([x-22,742,x+22,786], fill=(16,28,38))
d.polygon([(x-34,880),(x-20,790),(x+28,790),(x+44,880)], fill=(16,28,38))
d.line([(x+24,800),(W*.44+150,892)], fill=(16,28,38), width=6)
d.rectangle([W*.60,884,W*.60+220,906], fill=(70,48,36))
label(img, "NARROWS LINUX  ·  NEHETHO / ININEW", dark=True).save(f"{OUT}/narrows-community-cree.png")

# 3 — Anishininew (Oji-Cree), northeast: lake fishing, geese migration
img = gradient((84,128,178),(226,214,180),(70,120,128)); d = ImageDraw.Draw(img, "RGBA")
geese(d, 16)
hills(d, 640, (84,122,102), 30, 400, 3); pines(d, 690, (40,78,66), 80, 150)
d.rectangle([0,730,W,H], fill=(72,124,138))
for _ in range(70):
    y = random.uniform(760,H-80); x = random.uniform(0,W)
    d.line([(x,y),(x+random.uniform(50,240),y)], fill=(235,240,235,95), width=3)
canoe(d, W*0.52, 830, 0.9)
label(img, "NARROWS LINUX  ·  ANISHININEW").save(f"{OUT}/narrows-community-oji-cree.png")

# 4 — Dakota Oyate, southwest prairie: buffalo on grassland
img = gradient((86,124,186),(248,196,120),(172,128,66)); d = ImageDraw.Draw(img, "RGBA")
d.ellipse([W*.80,100,W*.80+170,270], fill=(255,238,190,245))
hills(d, 660, (206,158,84), 28, 520, 1); hills(d, 800, (176,126,60), 22, 420, 4)
buffalo(d, W*0.42, 800, 1.0); buffalo(d, W*0.72, 860, 0.62)
reeds(d, 920, (150,106,52,200), 420)
label(img, "NARROWS LINUX  ·  DAKOTA OYATE").save(f"{OUT}/narrows-community-dakota.png")

# 5 — Denesuline (Dene), far north: caribou on tundra
img = gradient((96,140,190),(220,226,214),(150,146,118)); d = ImageDraw.Draw(img, "RGBA")
hills(d, 600, (150,152,132), 40, 460, 2); hills(d, 740, (128,128,104), 30, 380, 5)
for _ in range(240):  # tundra colour patches
    x,y = random.uniform(0,W), random.uniform(760,H-60); r = random.uniform(10,44)
    col = random.choice([(168,92,58),(146,120,70),(110,128,84),(188,140,80)])
    d.ellipse([x-r,y-r*.4,x+r,y+r*.4], fill=col+(180,))
caribou(d, W*0.44, 790, 1.0); caribou(d, W*0.74, 850, 0.6)
label(img, "NARROWS LINUX  ·  DENESULINE").save(f"{OUT}/narrows-community-dene.png")

# 6 — All communities: storytelling fire, four seasons sky
img = gradient((14,26,58),(52,64,102),(34,44,52)); d = ImageDraw.Draw(img, "RGBA")
for _ in range(420):
    x,y = random.uniform(0,W), random.uniform(0,640); r = random.uniform(.7,2.6)
    d.ellipse([x-r,y-r,x+r,y+r], fill=(255,255,255,205))
d.ellipse([W*.84,90,W*.84+110,200], fill=(242,244,238,255))
pines(d, 760, (10,28,36), 120, 200); hills(d, 820, (22,38,42), 20, 400, 1)
# fire + circle of seated silhouettes (storytelling, generic)
cx, cy = W*0.5, 920
for r, col in [(120,(240,140,60,70)),(78,(248,176,80,110)),(42,(255,220,150,200))]:
    d.ellipse([cx-r,cy-r*.62,cx+r,cy+r*.62], fill=col)
for a in range(0, 360, 45):
    x = cx + math.cos(math.radians(a))*300; y = cy + math.sin(math.radians(a))*86
    if y < cy-40: continue
    d.ellipse([x-20,y-92,x+20,y-52], fill=(8,16,22))
    d.polygon([(x-38,y+16),(x-22,y-56),(x+22,y-56),(x+38,y+16)], fill=(8,16,22))
label(img, "NARROWS LINUX  ·  WHERE THE WATERS MEET").save(f"{OUT}/narrows-community-storytelling.png")

print("wrote 6 community wallpapers")
