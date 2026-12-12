"""Write a one-line Yelp review from an instant-noodle packet's point of view."""

import os
from pathlib import Path

LINE = (
    "★★☆☆☆ Third time this week he boiled me at 2 a.m. beside an unwashed mug, "
    "whispering to homework due at 9; I came with flavor packets, yet somehow "
    "I'm the only one here with a plan."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"entry line is {len(LINE)} characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
