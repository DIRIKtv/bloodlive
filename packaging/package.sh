#!/bin/sh
# Builds a release archive for this system into dist/: sh packaging/package.sh
# Windows needs $MPV_DLL (libmpv-2.dll). Linux needs wgpu-native in /usr/local.
set -eu
cd "$(dirname "$0")/.."
version=$(sed -n 's/^ *version: "\(.*\)"$/\1/p' package.blood | head -n 1)
grep -q "VERSION: str = \"$version\"" src/state.blood || { echo "package.blood and src/state.blood name different versions" >&2; exit 1; }
mkdir -p dist build
stage() { # NAME: an empty folder to fill
    [ ! -e "dist/$1" ] || { echo "dist/$1 exists; move it away first" >&2; exit 1; }
    mkdir -p "dist/$1"
}
case "$(uname -s)" in
MINGW*|MSYS*|CYGWIN*)
    name="BloodLive-$version-windows-x86_64"
    blood build -o build/bloodlive.exe
    stage "$name"
    cp build/bloodlive.exe "dist/$name/BloodLive.exe"
    cp "$MPV_DLL" "dist/$name/libmpv-2.dll"
    mkdir "dist/$name/fonts"
    cp assets/fonts/* "dist/$name/fonts/"
    cp LICENSE THIRD-PARTY.md assets/sample.mp4 "dist/$name/"
    cp -r licenses "dist/$name/"
    (cd dist && 7z a -tzip -mx=9 -bso0 "$name.zip" "$name")
    ;;
Linux)
    name="BloodLive-$version-linux-x86_64"
    blood build -o build/bloodlive
    stage "$name"
    cp build/bloodlive packaging/install.sh packaging/bloodlive.desktop assets/icon/bloodlive.png assets/sample.mp4 LICENSE THIRD-PARTY.md "dist/$name/"
    cp -r licenses "dist/$name/"
    mkdir "dist/$name/fonts"
    cp assets/fonts/* "dist/$name/fonts/"
    tar -C dist -czf "dist/$name.tar.gz" "$name"
    ;;
Darwin)
    name="BloodLive-$version-macos-arm64"
    blood build -o build/bloodlive
    stage "$name"
    app="dist/$name/BloodLive.app/Contents"
    mkdir -p "$app/MacOS" "$app/Resources/fonts"
    cp build/bloodlive "$app/MacOS/bloodlive"
    cp assets/icon/bloodlive.icns assets/sample.mp4 "$app/Resources/"
    cp assets/fonts/* "$app/Resources/fonts/"
    sed "s/@VERSION@/$version/g" packaging/Info.plist > "$app/Info.plist"
    cp LICENSE THIRD-PARTY.md "$app/Resources/"
    cp -r licenses "$app/Resources/"
    codesign --force --sign - "dist/$name/BloodLive.app"
    ditto -c -k --keepParent "dist/$name/BloodLive.app" "dist/$name.zip"
    ;;
esac
ls -l dist
