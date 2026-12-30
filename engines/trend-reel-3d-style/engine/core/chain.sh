#!/bin/bash
# everything after plan.py: render -> in-betweens -> titles/effects -> final MP4s. Resumable: just run it again.
cd "$(dirname "$0")"; PY=${PY:-../.venv/bin/python}; mkdir -p seg out; rm -f work/chain.done
[ -f work/mix.wav ] || { echo "run mix.py first"; exit 1; }
bash render.sh; $PY rife.py > work/rife.txt 2>&1
read -r N NAME <<< $(python3 -c "import reel;print(reel.N,reel.NAME)"); D=$(python3 -c "print($N/30)")
$PY - $N <<'E' || exit 1
import os,sys; m=[f for f in range(int(sys.argv[1])) if not(os.path.exists(f'frames/f{f:04d}.png') or os.path.exists(f'frames/m{f:04d}.jpg'))]
if m: print('missing frames',m); sys.exit(1)
E
rm -f seg/s*.mp4; seq 0 76 $((N-1)) | xargs -P ${JOBS:-3} -I{} bash -c 'e=$(({}+76)); [ $e -gt '$N' ] && e='$N'; '$PY' post.py seg frames {} $e seg/s$(printf %04d {}).mp4' > work/post.txt 2>&1 || { cat work/post.txt; exit 1; }
for f in seg/s????.mp4; do echo "file '$PWD/$f'"; done > work/list.txt
for v in "mix:" "mix_sfx:_SFX_ONLY"; do [ -f work/${v%%:*}.wav ] && ffmpeg -v error -y -f concat -safe 0 -i work/list.txt -i work/${v%%:*}.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -t $D -movflags +faststart out/$NAME${v##*:}.mp4; done
echo ok > work/chain.done
