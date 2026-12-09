from PIL import Image, ImageDraw, ImageFilter, ImageFont
import random, glob
random.seed(7)
W, H = 1200, 630
img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
for y in range(H):  # night sky gradient
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(29 - 18*t), int(47 - 27*t), int(85 - 49*t)))
for _ in range(90):  # stars
    x, y = random.randint(0, W), random.randint(0, 300)
    d.point((x, y), fill=(200, 210, 230))
# skyline silhouette
sil = (8, 14, 26)
base = 470
d.rectangle([0, base, W, H], fill=sil)
blds = [(60,380,140),(140,410,210),(210,330,260),(260,395,340),(340,360,380),(380,300,410),(410,360,470),
        (470,400,560),(560,340,600),(600,280,622),(622,340,660),(660,390,760),(760,350,820),(820,410,900)]
for x1, top, x2 in blds:
    d.rectangle([x1, top, x2, base], fill=sil)
d.polygon([(380,300),(395,250),(410,300)], fill=sil)   # spire
d.polygon([(600,280),(611,215),(622,280)], fill=sil)   # spire
d.ellipse([205,300,265,360], fill=sil)                 # dome
# Bridge of Lions
d.rectangle([880, 455, W, 468], fill=sil)
for x in (930, 1050):
    d.rectangle([x, 400, x+18, 468], fill=sil)
    d.polygon([(x-4,400),(x+9,380),(x+22,400)], fill=sil)
# water
for y in range(base+12, H):
    t = (y - base) / (H - base)
    d.line([(0, y), (W, y)], fill=(int(14+6*t), int(24+8*t), int(44+10*t)))
# lights (glow layer)
glow = Image.new("RGB", (W, H), (0, 0, 0))
g = ImageDraw.Draw(glow)
pts = []
for x1, top, x2 in blds:
    for _ in range(int((x2-x1)/5)):
        pts.append((random.randint(x1, x2), random.randint(top, base)))
for i in range(0, 320, 7):  # bridge string lights
    pts.append((880+i, 455 + int(6*abs(((i/60) % 2) - 1))))
for x, y in pts:
    g.ellipse([x-2, y-2, x+2, y+2], fill=(246, 213, 142))
blur = glow.filter(ImageFilter.GaussianBlur(5))
img = Image.composite(img, img, Image.new("L", (W, H), 255))
from PIL import ImageChops
img = ImageChops.add(img, blur)
img = ImageChops.add(img, glow)
# reflections
refl = glow.crop((0, 300, W, base)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(4)).resize((W, H-base-12))
refl = Image.eval(refl, lambda v: int(v*0.35))
img.paste(ImageChops.add(img.crop((0, base+12, W, H)), refl), (0, base+12))

d = ImageDraw.Draw(img)
def font(names, size):
    for n in names:
        f = glob.glob(f"/usr/share/fonts/**/{n}", recursive=True)
        if f: return ImageFont.truetype(f[0], size)
    return ImageFont.load_default()
serif = font(["DejaVuSerif-Bold.ttf", "LiberationSerif-Bold.ttf"], 64)
serif_i = font(["DejaVuSerif-BoldItalic.ttf", "LiberationSerif-BoldItalic.ttf"], 60)
sans = font(["DejaVuSans.ttf", "LiberationSans-Regular.ttf"], 28)
sans_b = font(["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"], 22)
d.text((60, 50), "WATCH ST. AUGUSTINE", font=sans_b, fill=(255, 122, 92))
d.text((60, 90), "Nights of Lights", font=serif, fill=(240, 244, 250))
d.text((60, 165), "2026–2027", font=serif_i, fill=(246, 213, 142))
d.text((60, 250), "Nov 21 – Jan 18  ·  Free  ·  Live cams, parking & shuttle days", font=sans, fill=(200, 210, 228))
img.save("nights-of-lights-og.jpg", quality=88)
print("ok")
