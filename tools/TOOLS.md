# Tools needed for movie generation

Checked on 4 Dec 2026, on the machine that set this repo up. Versions change — run `tools/setup.sh` to re-check.

## Already installed and working

- ffmpeg / ffprobe 8.1.2 — cutting, trimming, stitching clips, extracting frames, checking audio
- Python 3.12.3, Pillow 10.2.0, numpy 1.26.4 — skill scripts (crop sheets, prompt building, face checks)
- bun 1.4.4, node 24.22.1, npm 10.9.4, curl 8.5.0, jq 1.7 — varg scripts and cloud render calls
- 145 GB free disk at setup time

## Missing on that machine — install before a full run

- `uv` — media-judge needs it to run its checks
- OpenCV for Python (`cv2`) — media-judge and face checks need it; not installed at setup
- libvmaf in ffmpeg — media-judge needs it for the YouTube upload / banding test; the ffmpeg build at setup did not have it
- faster-whisper — only if voice is checked word-for-word against the script

Install those with your system package manager / `pip`, then re-run `tools/setup.sh`.

## Accounts / keys — none stored here, ever

No image/video API keys were in the environment at setup (no VARG_API_KEY, Gemini, Fal, Replicate, OpenAI, or xAI key). Keys live in the environment / secure storage, never in a file in this repo.

- With varg connected: Nano Banana for stills, Kling / Seedance for video, with caching.
- Without it: generation uses Muse's built-in image/video tools, with the same passports, sheets, and scene structure.

## Skills in this repo

Vendored copies live in `skills/` — see `SKILLS.md` for the list, sources, and install commands. They are MIT-licensed, from vargHQ/skills and GenielabsOpenSource/style-consistency-ai. Re-install from source with the commands in `SKILLS.md` to get updates; the vendored copies are the versions used at setup, so a movie can be rebuilt from this repo alone.
