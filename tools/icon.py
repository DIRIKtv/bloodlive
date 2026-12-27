"""Draws the app icon into assets/icon: python tools/icon.py (needs Pillow)."""
import math
import pathlib

from PIL import Image, ImageChops, ImageDraw, ImageFilter

S = 2048
out = pathlib.Path(__file__).resolve().parent.parent / "assets" / "icon"
mix = lambda a, b, t: tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def ramp(top, low, y0, y1):
    strip = Image.new("RGB", (1, S))
    for y in range(S):
        strip.putpixel((0, y), mix(top, low, min(max((y - y0) / (y1 - y0), 0), 1)))
    return strip.resize((S, S))


def drop(k, ox, oy):
    touch = 0.95  # where straight sides from the tip meet the circle
    points = [(ox + 12 * k, oy + 1.5 * k)]
    for i in range(721):
        a = touch + (math.tau - 2 * touch) * i / 720
        points.append((ox + (12 + math.sin(a) * 7.6) * k, oy + (14.8 - math.cos(a) * 7.6) * k))
    return points


def draw(pad):
    tile = Image.new("L", (S, S), 0)
    ImageDraw.Draw(tile).rounded_rectangle((pad, pad, S - pad, S - pad), (S - 2 * pad) * 0.225, fill=255)
    art = ramp((42, 20, 78), (9, 2, 22), pad, S - pad)
    k = (S - 2 * pad) * 0.033
    ox, oy = S / 2 - 12 * k, S / 2 - 12.2 * k
    shape = Image.new("L", (S, S), 0)
    ImageDraw.Draw(shape).polygon(drop(k, ox, oy), fill=255)
    glow = shape.filter(ImageFilter.GaussianBlur(S * 0.05)).point(lambda v: v * 0.55)
    art.paste((112, 60, 255), mask=glow)
    art.paste(ramp((255, 92, 122), (82, 39, 255), oy + 1.5 * k, oy + 22.5 * k), mask=shape)
    ImageDraw.Draw(art).polygon([(ox + x * k, oy + y * k) for x, y in ((9.9, 11.4), (9.9, 18.2), (15.8, 14.8))], fill=(255, 255, 255))
    art = art.convert("RGBA")
    art.putalpha(tile)
    return art


out.mkdir(parents=True, exist_ok=True)
full = draw(0)
full.resize((512, 512), Image.LANCZOS).save(out / "bloodlive.png", optimize=True)
sizes = [16, 20, 24, 32, 40, 48, 64, 128, 256]
images = [full.resize((n, n), Image.LANCZOS) for n in sizes]
images[-1].save(out / "bloodlive.ico", sizes=[(n, n) for n in sizes], append_images=images[:-1])
# macOS icons keep a margin around the tile.
draw(int(S * 0.098)).resize((1024, 1024), Image.LANCZOS).save(out / "bloodlive.icns")
