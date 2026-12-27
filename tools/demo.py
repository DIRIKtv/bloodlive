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


ABOUT = ["A crew sets out before dawn and finds the harbor empty.", "Two old friends return to the town they left as children, and nothing is where they put it.",
         "The week's stories, with guests in the studio and reports from three continents.", "An engineer listens to machines nobody else can hear."]
FILMS = {
    "Drama": ["The Long Winter", "Paper Cities", "A Room by the Sea", "Letters Home", "Second Spring", "The Glass Orchard", "What the River Kept", "Slow Light"],
    "Science fiction": ["Orbit of Glass", "The Last Signal", "Red Horizon", "Station Nine", "Afterlight", "The Quiet Planet"],
    "Thriller": ["Night Ferry", "The Third Key", "Cold Harbor", "Undertow", "No Forwarding Address", "Blackout Hour"],
    "Comedy": ["Four Weddings Too Many", "The Understudy", "Bad Neighbors Club", "Lost Luggage"],
}
SERIES = {"Drama": ["Harbor Lights", "The Night Shift", "Northern Line", "Salt"], "Documentary": ["Hidden Rivers", "Deep Field Stories", "Makers"]}
EPISODES = ["Arrivals", "The Wrong House", "Low Tide", "A Favor", "Signal", "Everything Must Go", "The Visitor", "Homecoming"]


def png(path, w, h, pixel):
    rows = b"".join(b"\0" + b"".join(bytes(pixel(x, y)) for x in range(w)) for y in range(h))
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))


def poster(path, seed):
    """A made-up film poster: a sky, a sun or moon, and layers of hills or towers."""
    r = random.Random(seed)
    sky = [[r.randint(10, 90) for _ in range(3)], [r.randint(120, 250) for _ in range(3)]]
    sun = (r.randint(30, 130), r.randint(40, 110), r.randint(12, 34))
    layers = []
    for k in range(3):
        hills = r.random() < 0.6
        steps = [r.randint(-26, 26) for _ in range(20)]
        layers.append((130 + k * 34, hills, steps, [int(c * (0.62 - k * 0.2)) for c in sky[1]]))

    def pixel(x, y):
        t = y / 240
        out = [int(sky[0][i] * (1 - t) + sky[1][i] * t) for i in range(3)]
        if (x - sun[0]) ** 2 + (y - sun[1]) ** 2 < sun[2] ** 2:
            out = [min(255, c + 110) for c in sky[1]]
        for top, hills, steps, ink in layers:
            i, f = divmod(x / 160 * (len(steps) - 1), 1)
            edge = top + (steps[int(i)] * (1 - f) + steps[int(i) + 1] * f if hills else steps[int(i)])
            if y > edge:
                out = ink
        return out + [255]
    png(path, 160, 240, pixel)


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
        at = now - now % 1800 - 3600 * 30 - r.choice([0, 900, 1800])
        while at < now + 3600 * 60:
            end = at + r.choice([1800, 2700, 3600, 5400, 7200])
            f = "%Y%m%d%H%M%S +0000"
            programmes.append(f'<programme start="{time.strftime(f, time.gmtime(at))}" stop="{time.strftime(f, time.gmtime(end))}" channel="{cid}"><title>{r.choice(SHOWS)}</title><desc>{r.choice(ABOUT)}</desc></programme>')
            at = end
(root / "www" / "list.m3u").write_text("\n".join(lines) + "\n", encoding="utf-8")
(root / "www" / "guide.xml").write_text("<tv>" + "\n".join(programmes) + "</tv>", encoding="utf-8")

# The same channels as a provider would list them, with untidy names, an archive, films and series.
panel = {"get_live_categories": [], "get_live_streams": [], "get_vod_categories": [], "get_vod_streams": [], "get_series_categories": [], "get_series": [], "get_vod_info": {}, "get_series_info": {}}
n = 0
for k, (g, names) in enumerate(GROUPS.items()):
    panel["get_live_categories"].append({"category_id": str(k + 1), "category_name": f"US| {g.upper()}"})
    for name in names:
        n += 1
        cid = name.lower().replace(" ", ".")
        art = f"{base}/{cid}.png" if (root / "www" / f"{cid}.png").exists() else ""
        mark = ["", " HD", " ᴴᴰ", " FHD", " 4K"][n % 5]
        panel["get_live_streams"].append({"num": n, "name": f"US| {name}{mark}", "stream_id": n, "stream_icon": art, "epg_channel_id": cid, "category_id": str(k + 1), "tv_archive": 1 if g != "Local" else 0, "tv_archive_duration": 3})
n = 0
for k, (g, names) in enumerate(FILMS.items()):
    panel["get_vod_categories"].append({"category_id": str(k + 1), "category_name": g})
    for name in names:
        n += 1
        poster(root / "www" / f"film-{n}.png", name)
        year = r.randint(1974, 2026)
        panel["get_vod_streams"].append({"stream_id": n, "name": f"EN| {name}{' 4K' if n % 4 == 0 else ''}", "stream_icon": f"{base}/film-{n}.png", "category_id": str(k + 1), "container_extension": "mp4", "rating": f"{r.randint(52, 91) / 10}"})
        panel["get_vod_info"][str(n)] = {"info": {"plot": r.choice(ABOUT) + " " + r.choice(ABOUT), "cast": "Ines Calloway, Tomas Reyk, Oda Lindqvist", "genre": g, "duration_secs": r.randint(5000, 8800), "releasedate": f"{year}-05-01"}}
n = 0
for k, (g, names) in enumerate(SERIES.items()):
    panel["get_series_categories"].append({"category_id": str(k + 1), "category_name": g})
    for name in names:
        n += 1
        poster(root / "www" / f"series-{n}.png", name + "s")
        panel["get_series"].append({"series_id": n, "name": name, "cover": f"{base}/series-{n}.png", "category_id": str(k + 1), "rating": f"{r.randint(60, 93) / 10}"})
        panel["get_series_info"][str(n)] = {
            "info": {"plot": r.choice(ABOUT), "cast": "Ines Calloway, Tomas Reyk", "genre": g, "releaseDate": "2021-09-01"},
            "episodes": {str(s): [{"id": str(n * 1000 + s * 100 + e), "episode_num": e, "title": EPISODES[(n + s + e) % 8], "container_extension": "mp4", "season": s, "info": {"duration_secs": r.randint(2400, 3400)}} for e in range(1, 9)] for s in range(1, 4)},
        }
(root / "www" / "panel.json").write_text(json.dumps(panel), encoding="utf-8")

pick = lambda name: next(u for u in urls if u.endswith("?c=" + name.lower().replace(" ", ".")))
own = lambda name: next(f"{base}/live/demo/demo/{c['stream_id']}.ts" for c in panel["get_live_streams"] if name in c["name"])
(root / "watched.json").write_text(json.dumps({"list": [
    {"kind": "film", "source": 2, "id": "9", "ext": "mp4", "title": "Orbit of Glass", "art": f"{base}/film-9.png", "pos": 2700, "length": 6900, "at": now - 4000},
    {"kind": "episode", "source": 2, "id": "1203", "ext": "mp4", "title": "Harbor Lights", "sub": "S2 E3, Homecoming", "art": f"{base}/series-1.png", "show": "1", "pos": 1900, "length": 2900, "at": now - 90000},
    {"kind": "film", "source": 2, "id": "15", "ext": "mp4", "title": "Night Ferry", "art": f"{base}/film-15.png", "pos": 600, "length": 6100, "at": now - 200000},
]}), encoding="utf-8")
(root / "settings.json").write_text(json.dumps({
    "sources": [
        {"id": 1, "name": "Demo channels", "kind": "m3u", "url": f"{base}/list.m3u"},
        {"id": 2, "name": "Provider", "kind": "xtream", "url": base, "user": "demo", "pass": "demo"},
    ],
    "active": 1,
    "favorites": [f(n) for n in ["Deep Field", "Cinema Rialto", "Night Drive"] for f in (pick, own)],
    "recents": [f(n) for n in ["Meridian News", "Pitchside", "Terra", "Red Reel", "Vinyl Hour", "Paper Boat"] for f in (pick, own)],
    "updates": False,
}), encoding="utf-8")
print(root)
