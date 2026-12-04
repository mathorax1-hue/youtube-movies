#!/bin/sh
# Re-check the tools needed for movie generation.
# Does not install API keys, and does not store any secret.
set -e
echo "Checking tools..."
for t in ffmpeg ffprobe python3 uv bun node npm curl jq; do
  if command -v "$t" >/dev/null 2>&1; then
    echo "OK $t: $($t --version 2>&1 | head -n 1)"
  else
    echo "MISSING $t"
  fi
done
python3 -c "import PIL; print('OK Pillow', PIL.__version__)" 2>&1 || echo "MISSING Pillow"
python3 -c "import cv2; print('OK opencv', cv2.__version__)" 2>&1 || echo "MISSING opencv (cv2)"
python3 -c "import numpy; print('OK numpy', numpy.__version__)" 2>&1 || echo "MISSING numpy"
ffmpeg -hide_banner -filters 2>&1 | grep -q libvmaf && echo "OK libvmaf in ffmpeg" || echo "MISSING libvmaf in ffmpeg"
echo "Skills in this repo:"
ls skills/
echo "Done. Install anything marked MISSING, then re-run this script."
