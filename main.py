import math
import os

from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (255, 214, 165))
d = ImageDraw.Draw(img, "RGBA")

# dawn wall bands + window with rising sun
for i in range(8):
    d.rectangle([0, i * 90, W, i * 90 + 90],
                fill=(255 - i * 6, 214 - i * 8, 165 - i * 4))
d.rounded_rectangle([700, 70, 960, 360], 24, fill=(255, 240, 200),
                    outline=(146, 96, 60), width=14)
d.ellipse([790, 210, 920, 340], fill=(255, 176, 66))
d.line([830, 70, 830, 360], fill=(146, 96, 60), width=10)
d.line([700, 215, 960, 215], fill=(146, 96, 60), width=10)

# floor, rug, bed
d.rectangle([0, 760, W, H], fill=(168, 110, 72))
d.ellipse([90, 860, 940, 1010], fill=(214, 96, 96))
d.ellipse([150, 885, 880, 990], fill=(232, 130, 120))
d.rounded_rectangle([330, 620, 990, 800], 36, fill=(94, 140, 190))
d.rounded_rectangle([330, 620, 990, 700], 36, fill=(120, 168, 214))
d.rounded_rectangle([560, 540, 970, 660], 60, fill=(255, 250, 240),
                    outline=(220, 205, 190), width=6)
d.rectangle([360, 790, 400, 880], fill=(110, 72, 44))
d.rectangle([920, 790, 960, 880], fill=(110, 72, 44))

# nightstand
d.rounded_rectangle([60, 640, 320, 830], 18, fill=(146, 96, 60))
d.rectangle([60, 640, 320, 680], fill=(170, 116, 74))
d.ellipse([172, 730, 208, 766], fill=(255, 214, 120))

# ---- orange cat, dead asleep on the pillow ----
# curled body
d.ellipse([590, 520, 940, 700], fill=(244, 141, 52))
d.ellipse([610, 545, 920, 685], fill=(250, 160, 74))
for x in range(660, 900, 55):  # stripes
    d.arc([x, 525, x + 60, 640], 200, 340, fill=(205, 102, 30), width=13)
# tail wrapping around, tip twitching up
d.arc([600, 540, 950, 730], 15, 165, fill=(230, 120, 40), width=42)
d.ellipse([905, 600, 960, 665], fill=(250, 160, 74))
# head resting on paws
d.ellipse([585, 455, 790, 650], fill=(250, 160, 74))
d.polygon([(610, 500), (625, 415), (685, 470)], fill=(244, 141, 52))
d.polygon([(700, 465), (765, 410), (775, 505)], fill=(244, 141, 52))
d.polygon([(628, 485), (635, 440), (665, 472)], fill=(255, 190, 170))
d.polygon([(722, 460), (752, 435), (758, 485)], fill=(255, 190, 170))
for x in (655, 690, 725):  # forehead stripes
    d.line([x, 465, x - 6, 505], fill=(205, 102, 30), width=10)
# closed happy eyes, nose, mouth, whiskers
d.arc([625, 530, 680, 575], 15, 165, fill=(90, 50, 30), width=9)
d.arc([700, 530, 755, 575], 15, 165, fill=(90, 50, 30), width=9)
d.polygon([(682, 575), (700, 575), (691, 590)], fill=(230, 110, 120))
d.arc([668, 580, 692, 605], 0, 140, fill=(90, 50, 30), width=6)
d.arc([692, 580, 716, 605], 40, 180, fill=(90, 50, 30), width=6)
for dy in (-14, 0, 14):
    d.line([640, 585 + dy, 565, 575 + dy * 2], fill=(255, 240, 225), width=5)
    d.line([745, 585 + dy, 820, 575 + dy * 2], fill=(255, 240, 225), width=5)
d.ellipse([620, 625, 710, 670], fill=(255, 214, 170))  # front paws
d.ellipse([700, 625, 790, 670], fill=(255, 214, 170))
# sleep bubbles drifting up (no letters)
for cx, cy, r in ((800, 430, 16), (845, 380, 24), (900, 315, 34)):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(140, 170, 220),
              width=7)

# ---- exhausted alarm clock on the nightstand ----
cx, cy, r = 190, 470, 130
# legs, splayed
d.line([cx - 70, cy + 105, cx - 105, cy + 175], fill=(70, 70, 90), width=18)
d.line([cx + 70, cy + 105, cx + 110, cy + 175], fill=(70, 70, 90), width=18)
d.ellipse([cx - 140, cy + 160, cx - 70, cy + 190], fill=(70, 70, 90))
d.ellipse([cx + 75, cy + 160, cx + 145, cy + 190], fill=(70, 70, 90))
# drooping bells
d.pieslice([cx - 165, cy - 190, cx - 35, cy - 70], 180, 360,
           fill=(220, 70, 70))
d.pieslice([cx + 35, cy - 190, cx + 165, cy - 70], 180, 360,
           fill=(220, 70, 70))
d.line([cx - 95, cy - 105, cx - 70, cy - 60], fill=(70, 70, 90), width=14)
d.line([cx + 95, cy - 105, cx + 70, cy - 60], fill=(70, 70, 90), width=14)
d.ellipse([cx - 22, cy - 185, cx + 22, cy - 145], fill=(255, 196, 64))
# body + face
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 84, 84),
          outline=(160, 44, 44), width=8)
d.ellipse([cx - r + 26, cy - r + 26, cx + r - 26, cy + r - 26],
          fill=(255, 250, 238))
for k in range(12):  # hour ticks, no numerals
    a = math.radians(k * 30)
    x1, y1 = cx + 82 * math.sin(a), cy - 82 * math.cos(a)
    x2, y2 = cx + 96 * math.sin(a), cy - 96 * math.cos(a)
    d.line([x1, y1, x2, y2], fill=(90, 80, 80), width=7)
# hands stuck at seven, second hand limp
d.line([cx, cy, cx - 48, cy + 52], fill=(60, 55, 70), width=13)
d.line([cx, cy, cx, cy - 78], fill=(60, 55, 70), width=10)
d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(220, 70, 70))
# pleading eyes above the hands, wobbly mouth
d.ellipse([cx - 62, cy - 72, cx - 28, cy - 38], fill=(255, 255, 255),
          outline=(90, 80, 80), width=4)
d.ellipse([cx + 28, cy - 72, cx + 62, cy - 38], fill=(255, 255, 255),
          outline=(90, 80, 80), width=4)
d.ellipse([cx - 40, cy - 58, cx - 24, cy - 42], fill=(50, 45, 60))
d.ellipse([cx + 40, cy - 58, cx + 56, cy - 42], fill=(50, 45, 60))
d.arc([cx - 34, cy + 48, cx + 34, cy + 92], 200, 340, fill=(90, 60, 60),
      width=7)
# sweat drops flying
for sx, sy in ((cx - 175, cy - 60), (cx + 165, cy - 95), (cx - 150, cy + 30)):
    d.polygon([(sx, sy - 26), (sx - 15, sy + 12), (sx + 15, sy + 12)],
              fill=(110, 185, 240))
    d.ellipse([sx - 15, sy - 2, sx + 15, sy + 26], fill=(110, 185, 240))

# arm blasting a trumpet at the cat, sound arcs
d.line([cx + 115, cy + 30, cx + 215, cy - 10], fill=(70, 70, 90), width=20)
d.polygon([(cx + 205, cy - 28), (cx + 330, cy - 95), (cx + 330, cy + 55),
           (cx + 205, cy + 8)], fill=(255, 196, 64), outline=(196, 138, 30))
d.ellipse([cx + 312, cy - 98, cx + 348, cy + 58], fill=(255, 220, 120),
          outline=(196, 138, 30), width=6)
for rr in (60, 105, 150):
    d.arc([cx + 330 - rr, cy - 20 - rr, cx + 330 + rr, cy - 20 + rr],
          -55, 55, fill=(240, 120, 60), width=11)
# other arm waving a tiny white flag of surrender
d.line([cx - 115, cy + 40, cx - 160, cy - 40], fill=(70, 70, 90), width=20)
d.line([cx - 160, cy - 40, cx - 160, cy - 150], fill=(120, 90, 60), width=9)
d.polygon([(cx - 160, cy - 150), (cx - 82, cy - 128), (cx - 160, cy - 100)],
          fill=(255, 255, 255), outline=(200, 200, 200))

os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")
