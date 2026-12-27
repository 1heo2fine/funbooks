"""Generate Roblox-style transparent face textures (blush, highlights, open mouths)."""
from PIL import Image, ImageDraw
import os
D = os.path.dirname(os.path.abspath(__file__)) + '/tex/'
DK, MOUTH, TONG, BLUSH, WH = (28, 20, 22, 255), (92, 18, 26, 255), (240, 110, 125, 255), (255, 105, 125, 150), (255, 255, 255, 255)

def canvas(): 
    im = Image.new('RGBA', (1024, 1024), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)

def eye_open(d, cx, cy, w=64, h=96):
    d.ellipse((cx - w, cy - h, cx + w, cy + h), fill=DK); d.ellipse((cx - w * .45, cy - h * .6, cx + w * .15, cy - h * .05), fill=WH)

def arc_eye(d, cx, cy, w=84):
    d.arc((cx - w, cy - w * .8, cx + w, cy + w * .8), 200, 340, fill=DK, width=30)

def blush(d):
    for cx in (230, 794): d.ellipse((cx - 85, 560, cx + 85, 650), fill=BLUSH)

def brow(d, p0, p1, w=26): d.line((p0, p1), fill=DK, width=w)

def smile_mouth(d, w=24): d.arc((372, 520, 652, 740), 25, 155, fill=DK, width=w)

def make():
    os.makedirs(D, exist_ok=True)
    def save(name, im): im.resize((512, 512), Image.LANCZOS).save(D + f'r_{name}.png')
    im, d = canvas(); blush(d); eye_open(d, 320, 420); eye_open(d, 704, 420); smile_mouth(d); save('smile', im)
    im, d = canvas(); blush(d); arc_eye(d, 320, 440); arc_eye(d, 704, 440)
    d.pieslice((340, 520, 684, 830), 0, 180, fill=MOUTH); d.pieslice((400, 690, 624, 830), 0, 180, fill=TONG); d.chord((340, 520, 684, 830), 0, 180, outline=DK, width=14); save('laugh', im)
    im, d = canvas(); blush(d)
    for cx in (320, 704): d.ellipse((cx - 95, 330, cx + 95, 520), fill=WH, outline=DK, width=10); d.ellipse((cx - 42, 380, cx + 42, 470), fill=DK); d.ellipse((cx - 22, 392, cx + 4, 418), fill=WH)
    brow(d, (230, 270), (400, 240)); brow(d, (624, 240), (794, 270)); d.ellipse((462, 600, 562, 760), fill=MOUTH, outline=DK, width=12); save('shock', im)
    im, d = canvas(); eye_open(d, 320, 450, 58, 86); eye_open(d, 704, 450, 58, 86)
    brow(d, (230, 380), (400, 320)); brow(d, (624, 320), (794, 380)); d.arc((392, 640, 632, 800), 205, 335, fill=DK, width=24); save('sad', im)
    im, d = canvas(); eye_open(d, 320, 450, 58, 80); eye_open(d, 704, 450, 58, 80)
    brow(d, (230, 320), (400, 390), 30); brow(d, (624, 390), (794, 320), 30); d.arc((392, 650, 632, 810), 205, 335, fill=DK, width=26); save('angry', im)
    im, d = canvas(); blush(d); arc_eye(d, 320, 440); arc_eye(d, 704, 440)
    for cx in (300, 724): d.polygon([(cx, 480), (cx - 36, 700), (cx + 36, 700)], fill=(90, 170, 255, 210))
    d.pieslice((360, 600, 664, 860), 180, 360, fill=MOUTH); save('cry', im)

if __name__ == '__main__': make(); print(os.listdir(D))
