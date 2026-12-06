#!/usr/bin/env python3
"""news-image-20261205 entry for make.fun.

Writes one image summing up 5 December 2026 world news to
/output/entry.png. Deterministic, no network: it copies the image
held in this repository (entry.jpg) byte-for-byte, so two runs
write the same bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.jpg")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"Wrote {DST} ({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    main()
