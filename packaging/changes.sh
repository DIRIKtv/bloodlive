#!/bin/sh
# Prints one version's section of CHANGELOG.md: sh packaging/changes.sh 0.1.0
awk -v want="## [$1]" 'index($0, "## [") == 1 { on = index($0, want) == 1; next } /^\[.*\]: / { next } on' "$(dirname "$0")/../CHANGELOG.md"
