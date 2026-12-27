#!/usr/bin/env bash
set -e
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
echo "Installing Born in Lore Python dependencies..."
python3 -m pip install -r "$DIR/requirements.txt"
echo "Installing Playwright Chromium..."
python3 -m playwright install chromium
if command -v ffmpeg >/dev/null 2>&1; then
  echo "FFmpeg detected: $(ffmpeg -version | head -n 1)"
else
  echo "WARNING: FFmpeg not found. Install via brew install ffmpeg (macOS) or sudo apt install ffmpeg (Linux)."
fi
echo "Born in Lore setup complete!"
