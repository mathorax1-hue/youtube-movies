# Tools needed for movie generation

Checked on 4 Dec 2026, updated after installing all missing tools the same day. Versions change — run `tools/setup.sh` to re-check.

## Installed and working

- ffmpeg / ffprobe 8.1.2 (system) — cutting, trimming, stitching clips, extracting frames, checking audio. This build has `vmafmotion` only, no `libvmaf`.
- Static ffmpeg 7.0.2, johnvansickle.com — **has `libvmaf`**. Local only, 77 MB binary, too large for GitHub. Download it again from https://johnvansickle.com/ffmpeg/releases/ffmpeg-release-amd64-static.tar.xz and put `ffmpeg` + `model/` in `tools/ffmpeg-libvmaf/` in the workspace. It is NOT stored in this repo.
- Python 3.12.3, Pillow, numpy, bun 1.4.4, node 24.22.1, curl, jq
- `uv` 0.13.12 — installed 4 Dec 2026. System pip failed on a Debian `typing_extensions` conflict, so Python packages live in a uv venv, not system pip.
- Movie venv: `venv/` in the workspace (not in this repo — it is rebuilt with `uv venv` + `uv pip install -r tools/requirements.txt`). Installed 4 Dec 2026:
  - opencv-python-headless 5.1.0.95 (cv2 5.1.0)
  - faster-whisper 1.2.1
  - Pillow 13.0.0, numpy 2.5.5
  - 25 packages total in the venv
- 145 GB free disk at setup time

## Skills in this repo

Vendored copies of all 17 skills live in `skills/` — see `SKILLS.md` for the list, sources, and install commands. They are MIT-licensed, from vargHQ/skills and GenielabsOpenSource/style-consistency-ai. Re-install from source with the commands in `SKILLS.md` to get updates; the vendored copies are the versions used at setup, so a movie can be rebuilt from this repo alone, without re-downloading the skills.

## Main generator — Muse (owner, 4 Dec 2026)

**Muse is the main video generator, not varg or any other provider.** Muse's built-in image/video tools generate stills and clips, with the same passports, sheets, and scene structure. A varg / other provider may be added later by the owner, but it is not required and it is not the main route.

YouTube upload is also later — the owner will give the YouTube account later. Until then, movies are made and checked here, not uploaded.

## Accounts / keys — none stored here, ever

No image/video API keys were in the environment at setup (no VARG_API_KEY, Gemini, Fal, Replicate, OpenAI, or xAI key). Keys live in the environment / secure storage, never in a file in this repo.

## What is NOT stored in this repo, and why

- The static ffmpeg binary (77 MB) and the Python venv (hundreds of MB, platform-specific) — too large / not portable for GitHub. `tools/setup.sh` and `tools/requirements.txt` rebuild them from the instructions here, so you do not have to guess again.
- API keys — never in a repo.
