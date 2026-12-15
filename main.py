#!/usr/bin/env python3
"""Write the one-line late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — my Roomba unionized overnight, staged a sit-in "
    "on my only shoes, and negotiated weekends off before it would move."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
