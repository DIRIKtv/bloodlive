"""Fails unless each PNG given was drawn: right size, not one flat colour, and not like another.
The aurora page must also show its backdrop: a top edge whose shades change from left to right."""
import hashlib
import pathlib
import struct
import sys
import zlib

seen = {}
bad = False
for name in sys.argv[1:]:
    path = pathlib.Path(name)
    if not path.exists():
        print(name, "is missing")
        log = path.with_suffix(".log")
        print(log.read_text(errors="replace") if log.exists() else "")
        bad = True
        continue
    raw = path.read_bytes()
    w, h = struct.unpack(">II", raw[16:24])
    at, data = 8, b""
    while at < len(raw):
        size, kind = struct.unpack(">I4s", raw[at:at + 8])
        if kind == b"IDAT":
            data += raw[at + 8:at + 8 + size]
        at += size + 12
    pixels = zlib.decompress(data)
    colours = len({pixels[i:i + 4] for i in range(1, len(pixels) - 4, 4001)})
    digest = hashlib.sha256(pixels).hexdigest()
    # Text on a plain page gives about 40 shades; a playing clip gives many more.
    ok = w >= 1280 and h >= 800 and colours > (60 if path.stem == "player" else 25) and digest not in seen
    if path.stem == "aurora":
        top = bytearray(pixels[1:1 + w * 4])
        # With nothing above it, a filtered first row stores differences from the pixel to the left.
        if pixels[0] in (1, 3, 4):
            for i in range(4, len(top)):
                top[i] = (top[i] + (top[i - 4] >> (pixels[0] == 3))) & 255
        edge = len({bytes(top[i:i + 4]) for i in range(0, len(top), 64)})
        if edge < 20:
            print(f"{name}: no backdrop, {edge} shades along the top edge")
            ok = False
    print(f"{name}: {w}x{h}, {colours} colours sampled, {'ok' if ok else 'WRONG'}" + (f", same as {seen[digest]}" if digest in seen else ""))
    seen[digest] = name
    bad |= not ok
sys.exit(bad)
