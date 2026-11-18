r"""Solution-page YouTube thumbnails: big headline left, D.J.'s photo filling the right side.

Run with the youtube-thumbnails venv (needs opencv, pillow, numpy):
  ~/GitHub\ Projects/youtube-thumbnails/.venv/bin/python thumbnails.py [OUT_DIR]

Photo = one frame from each raw video (RAW_DIR), picked by eye. The wall logo behind
D.J. is painted out so a cut-off logo never shows in the crop.
"""
import os
import subprocess
import sys
import tempfile

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fonts", "BebasNeue.ttf")
RAW_DIR = os.path.expanduser("~/Desktop")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/Desktop/solution-videos-edited/thumbnails")

NAVY, STRIP, GOLD, WHITE = (21, 44, 84), (14, 32, 64), (255, 190, 69), (255, 255, 255)
W, H, STRIP_H = 1920, 1080, 140
PHOTO_X = 1060            # photo panel runs from here to the right edge
TEXT_L, TEXT_MAX_W = 60, 1090

# id: (raw file, frame time in seconds, three headline lines; line 2 is gold)
VIDEOS = {
    "SP-01": ("SP-01-i-need-more-leads-RAW.mov", 85, ["YOUR LEADS", "ARE IN", "YOUR PHONE"]),
    "SP-21": ("SP-21-call-your-sphere-RAW.mov", 76, ["THEY SAID", "YES.", "THEN VANISHED"]),
    "SP-25": ("SP-25-behind-on-ai-RAW.mov", 112, ["AI ISN'T", "BAD.", "YOUR PROMPT IS"]),
    "SP-27": ("SP-27-is-this-still-worth-it-RAW.mov", 13, ["QUIT OR", "STAY?", "DO THIS MATH"]),
    "SP-28": ("SP-28-new-agent-what-to-do-first-RAW.mov", 31, ["SKIP THE", "LOGO.", "TEXT 100 FIRST"]),
    "SP-29": ("SP-29-burning-savings-RAW.mov", 22, ["NEW AGENT PAY:", "$8,000", "THE FIX"]),
    "SP-30": ("SP-30-feel-like-a-fraud-RAW.mov", 13, ["MOST BUYERS", "MEET", "ONE AGENT"]),
}


def grab(raw, t):
    tmp = tempfile.NamedTemporaryFile(suffix=".png", delete=False).name
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", os.path.join(RAW_DIR, raw),
                    "-frames:v", "1", tmp], check=True)
    img = cv2.imread(tmp)
    os.unlink(tmp)
    return img


def remove_wall_logo(img):
    """Paint out the white wall logo (top-left of the wall) without touching hair."""
    x0, y0, x1, y1 = 440, 150, 680, 290
    roi = img[y0:y1, x0:x1]
    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
    b, g, r = [roi[:, :, i].astype(int) for i in range(3)]
    # logo = pale and still blue-leaning; blond hair is red-leaning, so r < b keeps hair out
    m = ((hsv[:, :, 2] > 150) & (hsv[:, :, 1] < 150) & (r < b) & (r > 110)).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    mask = np.zeros(img.shape[:2], np.uint8)
    mask[y0:y1, x0:x1] = m
    return cv2.inpaint(img, mask, 7, cv2.INPAINT_TELEA)


def face_box(img):
    cas = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    faces = cas.detectMultiScale(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), 1.1, 6, minSize=(200, 200))
    if len(faces) == 0:
        return (600, 250, 320, 320)
    return max(faces, key=lambda f: f[2] * f[3])


def photo_panel(img):
    """Crop around the face so the head fills most of the panel, face right of the fade."""
    pw, ph = W - PHOTO_X, H - STRIP_H
    fx, fy, fw, fh = face_box(img)
    cw = int(fw * 2.05)                 # crop width in source px: head ~2/3 of the panel
    ch = int(cw * ph / pw)
    cx = fx + fw / 2 - cw * 0.56        # face sits a little right of panel center
    cy = fy + fh / 2 - ch * 0.47
    cx = int(min(max(cx, 0), img.shape[1] - cw))
    cy = int(min(max(cy, 0), img.shape[0] - ch))
    crop = cv2.resize(img[cy:cy + ch, cx:cx + cw], (pw, ph), interpolation=cv2.INTER_LANCZOS4)
    return Image.fromarray(cv2.cvtColor(crop, cv2.COLOR_BGR2RGB))


def fit(draw, text, cap, max_w):
    size = cap
    while size > 60:
        f = ImageFont.truetype(FONT, size)
        l, t, r, b = draw.textbbox((0, 0), text, font=f)
        if r - l <= max_w:
            return f, (l, t, r, b)
        size -= 4
    return f, (l, t, r, b)


def render(sp, raw, t, lines):
    canvas = Image.new("RGB", (W, H), NAVY)
    panel = photo_panel(remove_wall_logo(grab(raw, t)))
    # fade the photo's left edge into the navy
    fade = np.ones((panel.height, panel.width), np.float32)
    ramp = 300
    fade[:, :ramp] = (np.linspace(0, 1, ramp) ** 1.6)[None, :]
    canvas.paste(panel, (PHOTO_X, 0), Image.fromarray((fade * 255).astype(np.uint8)))

    d = ImageDraw.Draw(canvas)
    fitted = [fit(d, s, 400 if i == 1 else 270, TEXT_MAX_W) for i, s in enumerate(lines)]
    gap = 34
    total = sum(b[3] - b[1] for _, b in fitted) + gap * 2
    y = (H - STRIP_H - total) // 2 + 4
    for i, (s, (f, (l, tp, r, b))) in enumerate(zip(lines, fitted)):
        # soft shadow so text holds up where a long line reaches the photo's faded edge
        d.text((TEXT_L - l + 5, y - tp + 5), s, font=f, fill=(8, 18, 40))
        d.text((TEXT_L - l, y - tp), s, font=f, fill=GOLD if i == 1 else WHITE)
        y += (b - tp) + gap

    d.rectangle([0, H - STRIP_H, W, H], fill=STRIP)
    d.rectangle([0, H - STRIP_H, W, H - STRIP_H + 8], fill=GOLD)
    mid = H - STRIP_H + 8 + (STRIP_H - 8) // 2
    d.text((70, mid), "D.J. PARIS", font=ImageFont.truetype(FONT, 104), fill=WHITE, anchor="lm")
    # stops short of the bottom-right corner, where YouTube puts the duration badge
    d.text((W - 280, mid), "KEEPING IT REAL PODCAST", font=ImageFont.truetype(FONT, 72), fill=GOLD, anchor="rm")

    out = os.path.join(OUT, f"{sp}-thumbnail.jpg")
    canvas.resize((1280, 720), Image.LANCZOS).save(out, quality=93)
    return out


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for sp, (raw, t, lines) in VIDEOS.items():
        print(render(sp, raw, t, lines))
