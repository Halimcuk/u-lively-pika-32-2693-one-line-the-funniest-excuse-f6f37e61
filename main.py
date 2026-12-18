#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "ExcuseMe turns the 7:42 train and your neighbour's escaped goat "
    "into one boss-ready late note in 8 seconds. "
    "Download it before Priya in HR asks twice."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
