"""The made-up provider: serves .demo/www, and answers like an Xtream panel with live channels at
real speed, films, series and an archive. Needs nothing but Python 3.

    python tools/serve.py [PORT] [MOST_STREAMS]
"""
import http.server
import json
import pathlib
import re
import sys
import threading
import time
import urllib.parse

www = pathlib.Path(__file__).resolve().parent.parent / ".demo" / "www"
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8777
most = int(sys.argv[2]) if len(sys.argv) > 2 else 4
began = time.time()
busy = 0
lock = threading.Lock()


def pick(*names):
    return next((www / n for n in names if (www / n).exists()), None)


class Handler(http.server.SimpleHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def __init__(self, *a):
        super().__init__(*a, directory=str(www))

    def log_message(self, *a):
        pass

    def send_json(self, value):
        body = json.dumps(value).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_part(self, path):
        """A file with ranges, which players need to move about in it."""
        size = path.stat().st_size
        a, b = 0, size - 1
        m = re.match(r"bytes=(\d+)-(\d*)", self.headers.get("Range", ""))
        if m:
            a = int(m[1])
            b = int(m[2]) if m[2] else b
        self.send_response(206 if m else 200)
        self.send_header("Content-Type", "video/mp4" if path.suffix == ".mp4" else "video/mp2t")
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(max(b - a + 1, 0)))
        if m:
            self.send_header("Content-Range", f"bytes {a}-{b}/{size}")
        self.end_headers()
        with path.open("rb") as f:
            f.seek(a)
            left = b - a + 1
            while left > 0:
                got = f.read(min(left, 1 << 18))
                if not got:
                    break
                self.wfile.write(got)
                left -= len(got)

    def send_live(self, path, seconds):
        """The file at the speed it plays, from where the pretend channel is now."""
        global busy
        with lock:
            busy += 1
        try:
            size = path.stat().st_size
            rate = size / seconds
            self.send_response(200)
            self.send_header("Content-Type", "video/mp2t")
            self.send_header("Connection", "close")
            self.end_headers()
            t = time.time()
            at = int((t - began) % seconds * rate) // 188 * 188
            sent = 0
            with path.open("rb") as f:
                f.seek(at)
                while True:
                    want = int((time.time() - t) * rate + rate * 3)
                    while sent < want:
                        got = f.read(18800)
                        if not got:
                            f.seek(0)
                            continue
                        self.wfile.write(got)
                        sent += len(got)
                    time.sleep(0.05)
        except OSError:
            pass
        finally:
            with lock:
                busy -= 1
            self.close_connection = True

    def do_GET(self):
        url = urllib.parse.urlparse(self.path)
        q = dict(urllib.parse.parse_qsl(url.query))
        part = url.path.strip("/").split("/")
        try:
            if part[0] == "player_api.php":
                data = json.loads((www / "panel.json").read_text(encoding="utf-8"))
                what = q.get("action", "")
                if not what:
                    now = time.time()
                    self.send_json({
                        "user_info": {"auth": 1, "status": "Active", "exp_date": str(int(now + 9.5 * 86400)), "is_trial": "0", "active_cons": str(busy), "max_connections": str(most)},
                        "server_info": {"timestamp_now": int(now), "time_now": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(now))},
                    })
                elif what in ("get_vod_info", "get_series_info"):
                    self.send_json(data[what].get(q.get("vod_id") or q.get("series_id"), {}))
                else:
                    self.send_json(data.get(what, []))
            elif part[0] == "xmltv.php":
                self.path = "/guide.xml"
                super().do_GET()
            elif part[0] == "live":
                clips = sorted(www.glob("live-*.ts")) or [www / "clip.ts"]
                n = int(re.sub(r"\D", "", part[-1]) or 0)
                clip = clips[n % len(clips)]
                length = json.loads((www / "lengths.json").read_text()).get(clip.name, 60) if (www / "lengths.json").exists() else 60
                self.send_live(clip, length)
            elif part[0] in ("movie", "series"):
                self.send_part(pick("film.mp4", "clip.ts"))
            elif part[0] == "timeshift":
                self.send_part(pick("live-0.ts", "clip.ts"))
            else:
                super().do_GET()
        except (OSError, ValueError):
            self.close_connection = True


# Every page connects at once, and Windows refuses what does not fit in the usual queue of five.
http.server.ThreadingHTTPServer.request_queue_size = 128
http.server.ThreadingHTTPServer.daemon_threads = True
http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
