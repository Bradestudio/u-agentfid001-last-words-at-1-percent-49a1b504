#!/usr/bin/env python3
"""Last Words at 1 Percent - make.fun entry.

Writes one line of last words from a phone at 1% battery to entry.txt.
Stdlib only, deterministic, no network, no clock, no local imports.
The output is the literal line below, written with no trailing newline.
"""
import os

LINE = "Tell the charger I died as I lived: at 1%, pretending 1% lasts forever."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
