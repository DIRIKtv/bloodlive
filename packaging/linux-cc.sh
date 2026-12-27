#!/bin/sh
# Clang for Blood's Linux build, with wgpu-native from $WGPU linked in statically.
# Use: WGPU=/path/to/wgpu-native BLOOD_CC=packaging/linux-cc.sh blood build -o bloodlive
exec "${CLANG:-clang}" -DUI_LINUX_HAS_WGPU=1 -I"$WGPU/include" -L"$WGPU/lib" "$@"
