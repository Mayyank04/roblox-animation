#!/bin/bash
# setup.sh <studio>   once per machine: makes <studio>/.venvb (Blender as a Python module) and <studio>/.venv (image, sound, smoothing tools)
set -e; S="$1"; [ -z "$S" ] && { echo "usage: setup.sh <studio>"; exit 1; }; mkdir -p "$S"; cd "$S"
command -v ffmpeg >/dev/null || { echo "ffmpeg is missing: install it first"; exit 1; }
ffmpeg -hide_banner -filters 2>/dev/null | grep -q rubberband || echo "WARNING: this ffmpeg has no rubberband filter; pitched sounds need it"
[ -d .venvb ] || { python3 -m venv .venvb; .venvb/bin/pip -q install bpy numpy; }   # bpy needs the Python version of its release (5.x: 3.13, 4.2-4.5: 3.11)
[ -d .venv ] || { python3 -m venv .venv; .venv/bin/pip -q install opencv-python-headless pillow numpy scipy soundfile librosa openvino; }
.venvb/bin/python -c "import bpy;print('blender',bpy.app.version_string)"; .venv/bin/python -c "import cv2,soundfile,openvino;print('tools ok')"
