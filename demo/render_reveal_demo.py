"""Demo only: the event film's name reveal as it is, and full-screen over a wide shot.

Reads the delivered film, writes stills and clips to demo/out. Not part of the pipeline.
"""
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

film, font_path, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
REVEAL_START, REVEAL_END = 6.37, 10.17      # the reveal shot in today's cut
WIDE_AT = 14.2                              # scene 1 opening shot, after its circled 1953 callout ends (13.96 s)
DATE, NAME = '29 MAY 1953', 'THE FIRST ASCENT OF EVEREST'
W, H, FPS = 1920, 1080, 30
out.mkdir(parents=True, exist_ok=True)


def run(*args):
    subprocess.run(args, check=True)


# As it is: a still at the date strike and the reveal itself, with its sound.
run('ffmpeg', '-y', '-loglevel', 'error', '-ss', '9.6', '-i', str(film), '-frames:v', '1',
    str(out / 'now_still.png'))
run('ffmpeg', '-y', '-loglevel', 'error', '-ss', str(REVEAL_START - 1.0), '-to', str(REVEAL_END + 0.3),
    '-i', str(film), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', str(out / 'now_reveal.mp4'))
# The wide shot the proposal uses, taken from the film itself.
run('ffmpeg', '-y', '-loglevel', 'error', '-ss', str(WIDE_AT), '-i', str(film), '-frames:v', '1',
    str(out / 'wide_source.png'))

wide = np.asarray(Image.open(out / 'wide_source.png').convert('RGB').resize((W, H)), np.float32)
ys = np.linspace(0, 1, H)[:, None, None]
shade = np.clip((ys - 0.35) / 0.65, 0, 1) * 0.72       # darker toward the bottom, for the text


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def zoom(img, z):
    if z <= 1.0001:
        return img
    h, w = img.shape[:2]
    cw, ch = int(w / z), int(h / z)
    x0, y0 = (w - cw) // 2, int((h - ch) * 0.4)
    crop = Image.fromarray(img[y0:y0 + ch, x0:x0 + cw].astype(np.uint8)).resize((w, h), Image.LANCZOS)
    return np.asarray(crop, np.float32)


def frame(t, lead=1.0):
    img = zoom(wide, 1.02 + 0.05 * ease(t / 4.0))
    img = img * (1 - shade)
    pic = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(pic)
    if t >= lead:                                   # the date strikes, as now, but centred
        u = (t - lead) / 0.16
        scale = 1.0 + 0.5 * (1 - ease(u))
        size = int(H * 0.17 * scale)
        f = ImageFont.truetype(font_path, size)
        tw = d.textlength(DATE, font=f)
        shake = 6 * math.sin(t * 90) * max(0.0, 1 - (t - lead) / 0.35)
        d.text(((W - tw) / 2 + shake, H * 0.50 - (scale - 1) * H * 0.08), DATE, font=f, fill=(255, 255, 255))
    if t >= lead + 0.45:                            # the name settles under it
        q = ease((t - lead - 0.45) / 0.5)
        f = ImageFont.truetype(font_path, int(H * 0.075))
        tw = d.textlength(NAME, font=f)
        d.text(((W - tw) / 2, H * 0.71 + (1 - q) * H * 0.03), NAME, font=f,
               fill=(240, 214, 150) if q >= 1 else tuple(int(c * q) for c in (240, 214, 150)))
    return pic


frames = out / 'frames'
frames.mkdir(exist_ok=True)
seconds = REVEAL_END - REVEAL_START
for i in range(int(seconds * FPS)):
    frame(i / FPS).save(frames / f'{i:04d}.png')
frame(3.2).save(out / 'proposed_still.png')
# Same sound as the reveal now has, so the two clips compare like for like.
run('ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(frames / '%04d.png'),
    '-ss', str(REVEAL_START), '-t', f'{seconds:.2f}', '-i', str(film), '-map', '0:v', '-map', '1:a?',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', str(out / 'proposed_reveal.mp4'))

# One picture with both, labelled.
a, b = Image.open(out / 'now_still.png').convert('RGB'), Image.open(out / 'proposed_still.png').convert('RGB')
side = Image.new('RGB', (W, H * 2 + 120), (18, 18, 18))
lab = ImageFont.truetype(font_path, 56)
d = ImageDraw.Draw(side)
d.text((30, 0), 'NOW: HALF-SCREEN PICTURE COLUMN', font=lab, fill=(255, 255, 255))
side.paste(a.resize((W, H)), (0, 60))
d.text((30, H + 60), 'PROPOSED: FULL SCREEN OVER THE FILM\'S OWN WIDE SHOT', font=lab, fill=(255, 255, 255))
side.paste(b, (0, H + 120))
side.resize((W // 2, (H * 2 + 120) // 2), Image.LANCZOS).save(out / 'compare.jpg', quality=88)
for p in frames.iterdir():
    p.unlink()
frames.rmdir()
print('done', sorted(p.name for p in out.iterdir()))
