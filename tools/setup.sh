#!/bin/sh
# Re-check the tools needed for movie generation.
# Does not install API keys, and does not store any secret.
# Venv and static ffmpeg can live in either of two places:
#  - in this repo: venv/, tools/ffmpeg-libvmaf/
#  - in the workspace next to this repo: ../venv/, ../tools/ffmpeg-libvmaf/
# (the second is how this studio is set up on 4 Dec 2026)
set -e
echo "Checking tools..."
for t in ffmpeg ffprobe python3 uv bun node npm curl jq; do
  if command -v "$t" >/dev/null 2>&1; then
    echo "OK $t: $($t --version 2>&1 | head -n 1)"
  else
    echo "MISSING $t"
  fi
done
VENV=""
for d in venv ../venv "$HOME/workspace/youtube-movies/venv"; do
  if [ -x "$d/bin/python" ]; then VENV="$d"; break; fi
done
if [ -n "$VENV" ]; then
  echo "OK venv: $VENV"
  "$VENV/bin/python" -c "import cv2; print('OK cv2', cv2.__version__)" 2>&1 || echo "MISSING cv2 in venv"
  "$VENV/bin/python" -c "import faster_whisper; print('OK faster_whisper')" 2>&1 || echo "MISSING faster_whisper in venv"
  "$VENV/bin/python" -c "import PIL, numpy; print('OK Pillow', PIL.__version__, 'numpy', numpy.__version__)" 2>&1 || echo "MISSING Pillow/numpy in venv"
else
  echo "MISSING venv — create it: uv venv venv && uv pip install --python venv/bin/python -r tools/requirements.txt"
fi
FFMPEG_LV=""
for f in tools/ffmpeg-libvmaf/ffmpeg ../tools/ffmpeg-libvmaf/ffmpeg "$HOME/workspace/youtube-movies/tools/ffmpeg-libvmaf/ffmpeg"; do
  if [ -x "$f" ]; then FFMPEG_LV="$f"; break; fi
done
if [ -n "$FFMPEG_LV" ]; then
  echo "OK static ffmpeg: $FFMPEG_LV"
  "$FFMPEG_LV" -hide_banner -filters 2>&1 | grep -q libvmaf && echo "OK libvmaf in static ffmpeg" || echo "MISSING libvmaf in static ffmpeg"
else
  echo "MISSING static ffmpeg with libvmaf — see tools/TOOLS.md (download from johnvansickle.com, local only, not in repo)"
fi
echo "Skills in this repo:"
ls skills/
echo "Done. Install anything marked MISSING, then re-run this script."
