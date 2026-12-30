#!/bin/bash
# go.sh <out> <spec> <spp> <pct>   test frames. spec: board | board2 | 12,40 | 0-90:3 | @file
cd "$(dirname "$0")"; mkdir -p work; P=${PROCS:-$(( ($(nproc)+1)/2 ))}
for ((i=0;i<P;i++)); do PART=$i/$P THREADS=2 ${BPY:-../.venvb/bin/python} r.py $1 $2 $3 $4 > work/log$i.txt 2>&1 & done; wait
grep -hE "Error|error:|Traceback|^  File .*(d|sets|kit|setkit|dirkit).py" work/log?.txt | head
grep -h "^F " work/log?.txt | awk '{split($NF,a,"+"); s+=a[2]; n++} END {if(n) print n, "frames, avg", s/n, "s each"}'
