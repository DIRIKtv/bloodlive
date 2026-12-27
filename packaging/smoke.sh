#!/bin/sh
# Draws the app's pages offscreen with a made-up profile and checks the pictures: smoke.sh EXE
# With ffmpeg installed it also plays a clip, which proves libmpv loads and frames reach the screen.
set -eu
exe=$1
cd "$(dirname "$0")/.."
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
sh tools/shots.sh "$exe" shots home live guide settings welcome search aurora blood
pages="home live guide settings welcome search aurora blood"
if [ -f .demo/www/clip.ts ]; then sh tools/shots.sh "$exe" shots player; pages="$pages player"
    grep "playing: 720p" shots/player.log || { cat shots/player.log; echo "The clip did not play"; exit 1; }
fi
"$py" tools/look.py $(for p in $pages; do echo "shots/$p.png"; done)
