#!/usr/bin/env python3
"""A houseplant's text after a week without water (<=160 chars)."""
import os

LINE = (
    "hi. day 7 without water. i've updated my will: spider plant "
    "gets my sunlight, you get the guilt, and the cactus gets to "
    "say 'told you so.'"
)
LIMIT = 160


def main():
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "."
    )
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
