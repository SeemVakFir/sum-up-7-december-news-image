#!/usr/bin/env python3
"""Sum up 7 December's world news in one image — make.fun entry.

Copies the front-page image held in this repository (art.png, a JPEG
under a .png name, which the bounty rules expressly allow) to
/output/entry.png. Byte-for-byte copy, so two runs write identical bytes.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "art.png")
OUTPUT = "/output/entry.png"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)


if __name__ == "__main__":
    main()
