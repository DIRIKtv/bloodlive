"""Fails unless each PNG given was drawn: right size, not one flat colour, and not like another."""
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
    ok = w >= 1280 and h >= 800 and colours > 40 and digest not in seen
    print(f"{name}: {w}x{h}, {colours} colours sampled, {'ok' if ok else 'WRONG'}" + (f", same as {seen[digest]}" if digest in seen else ""))
    seen[digest] = name
    bad |= not ok
sys.exit(bad)
