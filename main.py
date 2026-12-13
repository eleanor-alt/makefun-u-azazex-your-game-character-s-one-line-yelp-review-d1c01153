#!/usr/bin/env python3
"""A video game character's one-line Yelp review of the player controlling them."""

from pathlib import Path


LINE = (
    "★★☆☆☆ It's-a me, Mario: this player respawned me straight into the same "
    "Goomba 14 times in World 1-1, then blamed my jump like his thumb was merely "
    "decorative. Would not die again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line length out of range: {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"

    primary = Path("/output/entry.txt")
    fallback = Path("./out/entry.txt")

    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(LINE + "\n", encoding="utf-8")
        out_path = primary
    except OSError:
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
        out_path = fallback

    print(f"Wrote {len(LINE)} chars to {out_path}")


if __name__ == "__main__":
    main()
