#!/usr/bin/env bash
# Usage: scripts/set-status.sh <nama-projek> <1-9>
# Status 9 ditolak melainkan approved_for_final=true (set oleh pengasas melalui: scripts/set-status.sh <nama> 8).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; f="$ROOT/projects/${1:?nama}/status.json"; n="${2:?1-9}"
labels=("" "Assets received" "Footage audit" "Transcription completed" "Storyboard awaiting approval" "Editing in progress" "Preview ready" "Founder revisions" "Approved" "Final rendering completed")
python3 -I - "$f" "$n" "${labels[$n]}" <<'PY'
import json,sys,datetime
f,n,label=sys.argv[1],int(sys.argv[2]),sys.argv[3]
d=json.load(open(f))
if n==9 and d.get("status")!=8: sys.exit("DITOLAK: render akhir hanya selepas status 08 Approved (kelulusan eksplisit pengasas).")
if n==8: d["approved_for_final"]=True
if n in (5,6,7): d["approved_for_final"]=False
d["status"]=n; d["label"]=label
d["history"].append({"status":n,"at":datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")})
json.dump(d,open(f,"w"),indent=2); print(f"{d['project']} -> {n:02d} {label}")
PY
