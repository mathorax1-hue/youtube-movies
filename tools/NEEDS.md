# Still needed — not installed yet

Everything that was missing on 4 Dec 2026 is now installed, except accounts/keys below.

## Installed 4 Dec 2026

- **Skills (12):** video-moodboard, varg-ai, varg-character-design, varg-previz, code-to-video-previz, kling-4-keyframe-film, kling-4-prompting, caption-styles, find-references, media-download, varg-video-editing, edit-footage-with-code. All vendored in `skills/`.
- **Tools:** `uv` 0.13.12; OpenCV for Python 5.1.0 (in the uv venv); faster-whisper 1.2.1 (in the uv venv); libvmaf via static ffmpeg 7.0.2 (local only, see `tools/TOOLS.md`).

## Accounts not yet connected

- varg (`VARG_API_KEY` or varg MCP), or Gemini / Fal / Replicate / OpenAI / xAI — one image/video provider, for the exact varg pipeline. Without one, generation uses Muse's built-in tools. This needs the user to connect it — it cannot be installed from a repo.
