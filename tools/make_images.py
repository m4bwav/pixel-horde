"""Build the README banner, logo, favicon, Workshop icon and per-zombie gallery images
from the cut-out stills. Usage: python tools/make_images.py STILLS_DIR"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

STILLS = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Z = json.load(open(os.path.join(ROOT, "tools", "zombies.json"), encoding="utf-8"))
FONT = "C:/Windows/Fonts/ariblk.ttf"

def still(zid):
    im = Image.open(os.path.join(STILLS, zid + "_c.png")).convert("RGBA")
    return im.crop(im.getbbox())

def up(im, k):
    return im.resize((im.width * k, im.height * k), Image.NEAREST)

def bg(w, h):
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)], fill=(int(24 + 20 * t), int(30 + 28 * t), int(26 + 14 * t), 255))
    d.rectangle([0, int(h * 0.82), w, h], fill=(34, 46, 30, 255))
    return im

def banner(ids, w=1280, h=640, title=True):
    im = bg(w, h)
    figs = [up(still(i), 2) for i in ids]
    gap = (w - 60 - sum(f.width for f in figs)) / max(1, len(figs) - 1)
    x = 30
    base = int(h * 0.9)
    for f in figs:
        im.alpha_composite(f, (int(x), base - f.height))
        x += f.width + gap
    if title:
        d = ImageDraw.Draw(im)
        f1, f2 = ImageFont.truetype(FONT, 104), ImageFont.truetype(FONT, 30)
        for txt, fnt, y, col in [("PIXEL HORDE", f1, 40, (156, 214, 120)),
                                 ("33 original pixel-art zombies for Garry's Mod", f2, 172, (235, 235, 225))]:
            tw = d.textlength(txt, font=fnt)
            d.text(((w - tw) / 2 + 5, y + 5), txt, font=fnt, fill=(0, 0, 0, 200))
            d.text(((w - tw) / 2, y), txt, font=fnt, fill=col)
    return im

out = lambda *p: os.path.join(ROOT, *p)
b = banner(["z15", "z01", "z13", "s2", "z24", "z19", "s1", "z11"])
b.convert("RGB").save(out(".github", "images", "banner.png"))

# logo: the clown's head on a rounded tile
head = still("z15")
head = head.crop((0, 0, head.width, int(head.height * 0.42)))
head = head.crop(head.getbbox())
k = max(1, 400 // max(head.size))
head = up(head, k)
logo = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
ImageDraw.Draw(logo).rounded_rectangle([8, 8, 504, 504], 80, fill=(36, 52, 34, 255))
logo.alpha_composite(head, ((512 - head.width) // 2, (512 - head.height) // 2))
logo.save(out(".github", "images", "logo.png"))
logo.save(out(".github", "images", "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])

# Workshop icon: 512x512 jpg, lineup without text
icon = bg(512, 512)
figs = [up(still(i), 2) for i in ["z13", "s2", "z15"]]
k = 490 / sum(f.width for f in figs)
figs = [f.resize((int(f.width * k), int(f.height * k)), Image.NEAREST) for f in figs]
x = 11
for f in figs:
    icon.alpha_composite(f, (x, 480 - f.height)); x += f.width
d = ImageDraw.Draw(icon)
fnt = ImageFont.truetype(FONT, 64)
tw = d.textlength("PIXEL HORDE", font=fnt)
d.text(((512 - tw) / 2 + 4, 24), "PIXEL HORDE", font=fnt, fill=(0, 0, 0))
d.text(((512 - tw) / 2, 20), "PIXEL HORDE", font=fnt, fill=(156, 214, 120))
icon.convert("RGB").save(out("docs", "images", "workshop_icon.jpg"), quality=90)

# gallery: one card per zombie, plus a full roster sheet
cards = []
for z in Z:
    c = bg(300, 330)
    f = up(still(z["id"]), 2)
    if f.width > 290 or f.height > 300:
        s = min(290 / f.width, 300 / f.height); f = f.resize((int(f.width * s), int(f.height * s)), Image.NEAREST)
    c.alpha_composite(f, ((300 - f.width) // 2, 310 - f.height))
    c.save(out("docs", "images", "zombies", z["slug"] + ".png"))
    cards.append((z, c))
cols = 8
rows = (len(cards) + cols - 1) // cols
sheet = Image.new("RGBA", (cols * 300, rows * 360), (20, 22, 20, 255))
d = ImageDraw.Draw(sheet); fnt = ImageFont.truetype(FONT, 20)
for i, (z, c) in enumerate(cards):
    x, y = (i % cols) * 300, (i // cols) * 360
    sheet.alpha_composite(c, (x, y))
    tw = d.textlength(z["name"], font=fnt)
    d.text((x + (300 - tw) / 2, y + 332), z["name"], font=fnt, fill=(230, 230, 220))
sheet.convert("RGB").save(out("docs", "images", "roster.png"))
print("ok", len(cards))
