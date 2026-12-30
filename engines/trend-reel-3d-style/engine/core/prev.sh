#!/bin/bash
# low-res motion preview of every 2nd frame -> work/pv
cd "$(dirname "$0")"; rm -rf work/pv; mkdir -p work; bash go.sh work/pv 0-$(python3 -c "import reel;print(reel.N-1)"):2 1 18
