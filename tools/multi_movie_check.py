#!/usr/bin/env python3
"""Multi-movie isolation check.

Usage: python3 tools/multi_movie_check.py movies/
       python3 tools/multi_movie_check.py <private-repo>/movies

Checks, from the files only:
- every movie folder has its own story bible, ledger, cast/, locations/
- no movie slug is duplicated
- no file in one movie references movies/<other-slug>/ or a cast/location
  file that only exists in another movie
- no scene card names a character that only exists in another movie

Prints PASS, or a list of exactly what is mixed. Exit 1 if anything is wrong.
Stdlib only.
"""
import re
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python3 tools/multi_movie_check.py movies/")
        return 2
    movies_root = Path(sys.argv[1])
    problems = []

    if not movies_root.is_dir():
        print(f"FAIL: movies folder not found: {movies_root}")
        return 1

    movies = sorted(p for p in movies_root.iterdir() if p.is_dir() and not p.name.startswith("."))
    # Ignore template folders
    movies = [p for p in movies if p.name not in ("template",)]
    if not movies:
        print(f"PASS: {movies_root} — no movies yet, nothing to mix")
        return 0

    slugs = [p.name for p in movies]
    if len(slugs) != len(set(slugs)):
        problems.append("duplicate movie slug / folder")

    # Map character name -> movies that have it
    char_to_movies = {}
    for movie in movies:
        cast_dir = movie / "cast"
        if cast_dir.is_dir():
            for f in cast_dir.glob("*.md"):
                char_to_movies.setdefault(f.stem, set()).add(movie.name)

    for movie in movies:
        slug = movie.name
        if not (movie / "storyboard" / "story-bible.md").exists():
            problems.append(f"{slug}: missing storyboard/story-bible.md")
        if not (movie / "continuity" / "ledger.md").exists():
            problems.append(f"{slug}: missing continuity/ledger.md")
        if not (movie / "cast").is_dir():
            problems.append(f"{slug}: missing cast/ folder")
        if not (movie / "locations").is_dir():
            problems.append(f"{slug}: missing locations/ folder")

        # Scan every text file in this movie for cross-movie references
        for f in sorted(movie.rglob("*")):
            if not f.is_file():
                continue
            if f.suffix.lower() not in (".md", ".txt", ".json", ".yml", ".yaml"):
                continue
            try:
                text = f.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            for other in slugs:
                if other == slug:
                    continue
                if f"movies/{other}/" in text or f"movies/{other}\n" in text:
                    problems.append(f"{slug}: {f.relative_to(movie)} references another movie: {other}")
            # Scene cards: character must exist in this movie's cast
            if "continuity/scene-" in str(f.relative_to(movie)):
                for m in re.finditer(r"-\s+([A-Za-z0-9_-]+)\s+—\s+passport", text):
                    name = m.group(1)
                    if name in char_to_movies and slug not in char_to_movies[name]:
                        problems.append(
                            f"{slug}: scene card {f.name} uses character {name} "
                            f"which only exists in {sorted(char_to_movies[name])}"
                        )

    if problems:
        print(f"FAIL: {len(problems)} problem(s) in {movies_root}")
        for p in problems:
            print(f" - {p}")
        return 1
    print(f"PASS: {movies_root} — {len(slugs)} movie(s) isolated: {', '.join(slugs)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
