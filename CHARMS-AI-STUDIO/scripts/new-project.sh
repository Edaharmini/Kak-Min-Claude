#!/usr/bin/env bash
# Usage: scripts/new-project.sh <nama-projek> <template A|B|C|D> [folder-footage-asal]
# Footage disalin (BUKAN dialih). Asal tidak disentuh.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
name="${1:?nama projek}"; tpl="${2:?template A|B|C|D}"; src="${3:-}"
dir="$ROOT/projects/$name"; mkdir -p "$dir"/{footage,transcript,storyboard,composition,assets,preview,render}
if [ -n "$src" ]; then cp -n -R "$src"/. "$dir/footage/"; fi
cat > "$dir/status.json" <<J
{"project":"$name","template":"$tpl","status":1,"label":"Assets received","approved_for_final":false,"history":[{"status":1,"at":"$(date -u +%FT%TZ)"}]}
J
echo "Projek dicipta: $dir (status 01)"
