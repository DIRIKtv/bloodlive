#!/bin/sh
# Renders pages of a built app without a window: tools/shots.sh EXE OUT_DIR PAGE...
# BLOODLIVE_HOME picks the profile; tools/demo.py makes one.
# FRAMES and ARGS (such as "--size 980x640 --pointer 300x500 --wheel 0x900") pass through.
exe=$1; out=$2; shift 2
mkdir -p "$out"
for page in "$@"; do
    "$exe" --page "$page" $ARGS --headless-render "$out/$page.png" --frames "${FRAMES:-240}" > "$out/$page.log" 2>&1 &
done
wait
