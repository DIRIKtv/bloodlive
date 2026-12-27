# Makes the made-up profile and serves its files until the script that reads this one ends.
py=$(command -v python3 || command -v python)
"$py" tools/demo.py
if command -v ffmpeg > /dev/null; then
    ffmpeg -v error -y -f lavfi -i "gradients=s=1280x720:r=25:d=60:c0=0x5227ff:c1=0xff5c7a:c2=0xffb27a:n=3:speed=0.02" -c:v mpeg2video -q:v 4 .demo/www/clip.ts
fi
# Every page connects at once, and Windows refuses what does not fit in the server's usual queue of five.
(cd .demo/www && exec "$py" -c "
import http.server as h
h.ThreadingHTTPServer.request_queue_size = 128
h.ThreadingHTTPServer(('127.0.0.1', 8777), h.SimpleHTTPRequestHandler).serve_forever()") > /dev/null 2>&1 &
server=$!
trap 'kill $server 2> /dev/null || true' EXIT
"$py" -c "
import time, urllib.request
for i in range(60):
    try: urllib.request.urlopen('http://127.0.0.1:8777/list.m3u', timeout=2); break
    except OSError: time.sleep(0.5)
else: raise SystemExit('The test server did not start')"
BLOODLIVE_HOME="$PWD/.demo"
command -v cygpath > /dev/null && BLOODLIVE_HOME=$(cygpath -w "$BLOODLIVE_HOME")
export BLOODLIVE_HOME
