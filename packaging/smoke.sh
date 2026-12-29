#!/bin/sh
# Draws the app's pages offscreen with a made-up profile and checks the pictures: smoke.sh EXE
# With ffmpeg installed it also plays a clip, which proves libmpv loads and frames reach the screen.
set -eu
exe=$1
cd "$(dirname "$0")/.."
. packaging/serve.sh
sh tools/shots.sh "$exe" shots home live guide categories settings welcome search aurora blood
pages="home live guide categories settings welcome search aurora blood"
# The pages that need a provider login, answered by the made-up one.
for few in "demand film series show" "tapes hiding playback subtitles" "recording app update limit picture controls"; do
    ARGS="--source Provider" sh tools/shots.sh "$exe" shots $few
    pages="$pages $few"
done
# A filter that libmpv does not know would cost the picture.
sh tools/shots.sh "$exe" shots filters
pages="$pages filters"
grep "filters: in place" shots/filters.log || { cat shots/filters.log; echo "The picture filters did not load"; exit 1; }
"$exe" --version || { echo "The command line did not answer"; exit 1; }
if [ -f .demo/www/clip.ts ]; then sh tools/shots.sh "$exe" shots player; pages="$pages player"
    grep "playing: 720p" shots/player.log || { cat shots/player.log; echo "The clip did not play"; exit 1; }
fi
"$py" tools/look.py $(for p in $pages; do echo "shots/$p.png"; done)
