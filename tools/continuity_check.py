#!/usr/bin/env python3
"""Continuity check for a YouTube movie folder.

Usage: python3 tools/continuity_check.py movies/<movie-name>

Checks, from the files only:
- every scene in storyboard/story-bible.md has a scene card, a still, and (if listed) a clip
- every character named in a scene card has a passport file in cast/
- every location named in a scene card has a card in locations/
- the ledger lists every scene
- every saved prompt contains the passport word-for-word (when prompts/*.txt exist)

Prints PASS, or a list of exactly what is missing. Exit 1 if anything is missing.
Stdlib only.
"""
import re
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python3 tools/continuity_check.py movies/<movie-name>")
        return 2
    root = Path(sys.argv[1])
    missing = []

    bible = root / "storyboard" / "story-bible.md"
    ledger = root / "continuity" / "ledger.md"
    if not bible.exists():
        missing.append(f"missing story bible: {bible}")
    if not ledger.exists():
        missing.append(f"missing continuity ledger: {ledger}")

    # Scene IDs from the bible, e.g. S01, S02
    scenes = []
    if bible.exists():
        text = bible.read_text(encoding="utf-8", errors="ignore")
        scenes = sorted(set(re.findall(r"\bS\d{2}\b", text)))
    if not scenes:
        missing.append("no scene IDs (S01, S02, ...) found in story-bible.md")

    ledger_text = ledger.read_text(encoding="utf-8", errors="ignore") if ledger.exists() else ""
    for s in scenes:
        if s not in ledger_text:
            missing.append(f"ledger does not list scene {s}")
        card = root / "continuity" / f"scene-{s}.md"
        if not card.exists():
            missing.append(f"missing scene card: {card}")
            continue
        card_text = card.read_text(encoding="utf-8", errors="ignore")
        # Characters: lines starting with "- <name> — passport" in the Characters section
        for m in re.finditer(r"-\s+([A-Za-z0-9_-]+)\s+—\s+passport", card_text):
            name = m.group(1)
            passport = root / "cast" / f"{name}.md"
            if not passport.exists():
                missing.append(f"scene {s}: no passport file for character {name} ({passport})")
        # Location card
        for m in re.finditer(r"locations/([A-Za-z0-9_-]+)\.png", card_text):
            place = m.group(1)
            if not (root / "locations" / f"{place}.png").exists():
                missing.append(f"scene {s}: no location card for {place}")
        # Still / video, if the card claims a file
        for m in re.finditer(r"(?:Still file|Video file):\s*(\S+)", card_text):
            f = m.group(1)
            if f and f not in ("-", "—") and not (root / f).exists():
                missing.append(f"scene {s}: listed file does not exist: {f}")

    # Prompts must contain the passport word-for-word
    prompts_dir = root / "scenes" / "prompts"
    if prompts_dir.exists():
        for prompt_file in sorted(prompts_dir.glob("*.txt")):
            prompt = prompt_file.read_text(encoding="utf-8", errors="ignore")
            for cast_file in sorted((root / "cast").glob("*.md")):
                cast_text = cast_file.read_text(encoding="utf-8", errors="ignore")
                m = re.search(r"```passport\n(.*?)```", cast_text, re.S)
                if m and m.group(1).strip() and m.group(1).strip() not in prompt:
                    missing.append(
                        f"prompt {prompt_file.name} does not contain the passport from {cast_file.name} word-for-word"
                    )

    if missing:
        print(f"FAIL: {len(missing)} missing item(s) in {root}")
        for item in missing:
            print(f" - {item}")
        return 1
    print(f"PASS: {root} — {len(scenes)} scene(s), ledger and scene cards present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
