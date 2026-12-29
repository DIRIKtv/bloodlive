"""Draws the app icon into assets/icon: python tools/icon.py (needs Pillow).

The mark is a drop cut by one groove, so that a play arrow sits inside it. The idea was drawn with
ChatGPT; this is the exact geometry, which `mark` in src/view.blood repeats for the header.
"""
import math
import pathlib

from PIL import Image, ImageDraw, ImageFilter

S = 2048
# In units of the drop's round part, whose middle is 0, 0.
TIP, TIP_R = -1.22, 0.19  # the rounded tip above it
TOUCH = math.acos((1 - TIP_R) / -TIP)  # where the straight sides leave each circle
SLOPE = 0.6
ARROW, GROOVE = 0.25, 0.42  # the arrow's point, and how wide the groove is beside it
MIDDLE = (TIP - TIP_R + 1) / 2
HEIGHT = 1 - TIP + TIP_R

out = pathlib.Path(__file__).resolve().parent.parent / "assets" / "icon"
mix = lambda a, b, t: tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def ramp(top, low, y0, y1):
    strip = Image.new("RGB", (1, S))
    for y in range(S):
        strip.putpixel((0, y), mix(top, low, min(max((y - y0) / (y1 - y0), 0), 1)))
    return strip.resize((S, S))


def drop():
    turn = lambda a, r, y: (math.sin(a) * r, y - math.cos(a) * r)
    tip = [turn(TOUCH * (i / 180 - 1), TIP_R, TIP) for i in range(361)]
    return tip + [turn(TOUCH + (math.tau - 2 * TOUCH) * i / 720, 1, 0) for i in range(721)]


def draw(pad, fill=0.62, groove=GROOVE):
    """`fill` is how much of the tile's height the drop takes."""
    side = S - 2 * pad
    k = side * fill / HEIGHT
    at = lambda x, y: (S / 2 + x * k, S / 2 + (y - MIDDLE) * k)
    shape = Image.new("L", (S, S), 0)
    pen = ImageDraw.Draw(shape)
    pen.polygon([at(*p) for p in drop()], fill=255)
    far, near = ARROW + groove, ARROW
    reach = 2.0
    pen.polygon([at(*p) for p in ((far, 0), (far - reach, -reach * SLOPE), (near - reach, -reach * SLOPE),
                                  (near, 0), (near - reach, reach * SLOPE), (far - reach, reach * SLOPE))], fill=0)
    # Takes the bite out of the sharp corners.
    shape = shape.filter(ImageFilter.GaussianBlur(k * 0.035)).point(lambda v: min(max((v - 118) * 13, 0), 255))
    tile = Image.new("L", (S, S), 0)
    ImageDraw.Draw(tile).rounded_rectangle((pad, pad, S - pad, S - pad), side * 0.225, fill=255)
    art = ramp((37, 38, 40), (13, 13, 14), pad, S - pad)
    art.paste((250, 250, 250), mask=shape)
    art = art.convert("RGBA")
    art.putalpha(tile)
    return art


out.mkdir(parents=True, exist_ok=True)
full, small = draw(0), draw(0, 0.76, 0.52)
full.resize((512, 512), Image.LANCZOS).save(out / "bloodlive.png", optimize=True)
sizes = [16, 20, 24, 32, 40, 48, 64, 128, 256]
# Small sizes get a larger drop and a wider groove, so that the arrow stays readable.
images = [(small if n <= 32 else full).resize((n, n), Image.LANCZOS) for n in sizes]
images[-1].save(out / "bloodlive.ico", sizes=[(n, n) for n in sizes], append_images=images[:-1])
# macOS icons keep a margin around the tile.
draw(int(S * 0.098)).resize((1024, 1024), Image.LANCZOS).save(out / "bloodlive.icns")
