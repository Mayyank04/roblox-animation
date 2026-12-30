#!/bin/bash
# native frames in work/order.txt -> frames/ (resumable: finished frames are skipped)
cd "$(dirname "$0")"; mkdir -p frames; P=${PROCS:-$(( ($(nproc)+1)/2 ))}
for ((i=0;i<P;i++)); do SKIP=1 PART=$i/$P THREADS=2 ${BPY:-../.venvb/bin/python} r.py frames @work/order.txt ${SPP:-3} 100 >> work/r$i.txt 2>&1 & done; wait
