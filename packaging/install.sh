#!/bin/sh
# Installs BloodLive for the current user. "sh install.sh --remove" takes it away again; settings stay.
set -eu
data="${XDG_DATA_HOME:-$HOME/.local/share}"
app="$data/bloodlive"
bin="$HOME/.local/bin/bloodlive"
entry="$data/applications/bloodlive.desktop"
icon="$data/icons/hicolor/512x512/apps/bloodlive.png"
if [ "${1:-}" = "--remove" ]; then
    rm -f "$bin" "$entry" "$icon" "$app/bloodlive" "$app/sample.mp4" "$app"/fonts/*.ttf "$app"/fonts/OFL*.txt
    rmdir "$app/fonts" "$app" 2>/dev/null || true
    echo "BloodLive was removed."
    exit 0
fi
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$app/fonts" "$HOME/.local/bin" "$data/applications" "$(dirname "$icon")"
cp "$here/bloodlive" "$app/bloodlive"
cp "$here/sample.mp4" "$app/sample.mp4"
cp "$here"/fonts/* "$app/fonts/"
cp "$here/bloodlive.png" "$icon"
ln -sf "$app/bloodlive" "$bin"
sed "s|^Exec=.*|Exec=\"$app/bloodlive\"|" "$here/bloodlive.desktop" > "$entry"
echo "Installed. Start BloodLive from your app menu, or run $bin"
