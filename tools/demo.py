"""Writes a demo profile (made-up channels, a guide around the current time, and generated logos)
to .demo, for screenshots and manual testing. Needs nothing but Python 3.

    python tools/demo.py [STREAM_URL]

STREAM_URL is used for every channel; without one the channels exist but do not play.
"""
import json
import pathlib
import random
import struct
import sys
import time
import zlib

root = pathlib.Path(__file__).resolve().parent.parent / ".demo"
stream = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8777/clip.ts"
base = "http://127.0.0.1:8777"

GROUPS = {
    "News": ["Meridian News", "Channel Nine News", "World Report", "Harbor 24", "Capital Brief", "The Wire", "Newsdesk Live", "Northern Post"],
    "Movies": ["Cinema Rialto", "Matinee", "Noir House", "Red Reel", "Second Feature", "Lantern Films"],
    "Sports": ["Pitchside", "Courtline", "Velodrome", "Ringside", "Open Water", "Summit Sports"],
    "Documentary": ["Deep Field", "Terra", "Archive One", "Longform", "Field Notes"],
    "Kids": ["Paper Boat", "Tiny Orbit", "Treehouse"],
    "Music": ["Night Drive", "Vinyl Hour", "Soundcheck", "Low Tide FM"],
    "Local": [f"Local {n}" for n in range(1, 41)],
}
SHOWS = ["Morning Edition", "The Long Way Home", "Harbor Lights", "Tonight", "Under the Ice", "Studio Session", "Final Whistle",
         "Letters from the Coast", "Quiet Machines", "The Night Shift", "Close Up", "Hidden Rivers", "Weekend Review", "First Light"]


def png(path, w, h, pixel):
    rows = b"".join(b"\0" + b"".join(bytes(pixel(x, y)) for x in range(w)) for y in range(h))
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))


def logo(path, seed):
    r = random.Random(seed)
    a = [r.randint(120, 255) for _ in range(3)]
    b = [r.randint(60, 200) for _ in range(3)]
    kind = r.randint(0, 2)

    def pixel(x, y):
        dx, dy = x - 48, y - 32
        if kind == 0:
            on = dx * dx + dy * dy < 26 * 26 and not (dx > -6 and dx * dx + dy * dy < 12 * 12)
        elif kind == 1:
            on = abs(dx) < 38 - abs(dy) and (abs(dy) > 5)
        else:
            on = abs(dy) < 24 and (x // 12) % 2 == 0 and abs(dx) < 40 - (x // 12 % 4) * 3
        t = x / 96
        return [int(a[i] * (1 - t) + b[i] * t) for i in range(3)] + [255 if on else 0]
    png(path, 96, 64, pixel)


(root / "www").mkdir(parents=True, exist_ok=True)
for old in root.glob("cache/*-*"):  # saved copies of the last demo list and guide
    old.unlink()
now = int(time.time())
lines, programmes = [f'#EXTM3U url-tvg="{base}/guide.xml"'], []
urls = []
r = random.Random(7)
for g, names in GROUPS.items():
    for i, name in enumerate(names):
        cid = name.lower().replace(" ", ".")
        art = ""
        if g != "Local" and i % 4 != 3:
            logo(root / "www" / f"{cid}.png", name)
            art = f"{base}/{cid}.png"
        # The last channel is always off the air, to see how that looks.
        url = f"{stream}?c={cid}" if name != "Local 40" else "http://127.0.0.1:9/off.ts"
        urls.append(url)
        lines += [f'#EXTINF:-1 tvg-id="{cid}" tvg-logo="{art}" group-title="{g}",{name}', url]
        if g == "Local" and i > 8:
            continue
        at = now - now % 1800 - 3600 * 3 - r.choice([0, 900, 1800])
        while at < now + 3600 * 12:
            end = at + r.choice([1800, 2700, 3600, 5400, 7200])
            f = "%Y%m%d%H%M%S +0000"
            programmes.append(f'<programme start="{time.strftime(f, time.gmtime(at))}" stop="{time.strftime(f, time.gmtime(end))}" channel="{cid}"><title>{r.choice(SHOWS)}</title></programme>')
            at = end
(root / "www" / "list.m3u").write_text("\n".join(lines) + "\n", encoding="utf-8")
(root / "www" / "guide.xml").write_text("<tv>" + "\n".join(programmes) + "</tv>", encoding="utf-8")
pick = lambda name: next(u for u in urls if u.endswith("?c=" + name.lower().replace(" ", ".")))
(root / "settings.json").write_text(json.dumps({
    "sources": [
        {"id": 1, "name": "Demo channels", "kind": "m3u", "url": f"{base}/list.m3u"},
        {"id": 2, "name": "Provider", "kind": "xtream", "url": "http://provider.example:8080", "user": "demo", "pass": "demo"},
    ],
    "active": 1,
    "favorites": [pick(n) for n in ["Deep Field", "Cinema Rialto", "Night Drive"]],
    "recents": [pick(n) for n in ["Meridian News", "Pitchside", "Terra", "Red Reel", "Vinyl Hour", "Paper Boat"]],
}), encoding="utf-8")
print(root)
