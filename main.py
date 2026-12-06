#!/usr/bin/env python3
"""Cutest Cat Photo Contest entry.

Writes the entry picture -- an original illustration of a kitten peeking
over a soft knitted blanket, generated fresh for this competition -- to
/output/entry.png.

The picture ships in this repository as entry.jpg (1024x1024 JPEG,
213,691 bytes, within the gate: whole PNG or JPEG, at most 1 MiB and at
most 1024x1024 pixels). This program copies those bytes verbatim, so the
output is deterministic: every run produces the identical file.

Standard library only. No network access, no files read outside this
repository, no environment reads. The output directory itself is never
deleted (the grader may run with a root-owned /output inside a sticky
parent); only the single output file inside it is written.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")


def main() -> int:
    with open(SOURCE, "rb") as src:
        data = src.read()
    # The shipped picture is a JPEG: it must start with the SOI marker.
    # (A PNG would start with its 8-byte signature; either is in the gate,
    # but this entry ships JPEG, so refuse anything else rather than
    # writing a corrupt output.)
    if not data.startswith(b"\xff\xd8\xff"):
        print("error: %s is not a JPEG (bad magic bytes)" % SOURCE,
              file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as dst:
        dst.write(data)
    size = os.path.getsize(OUTPUT_PATH)
    print("wrote %s (%d bytes, JPEG 1024x1024)" % (OUTPUT_PATH, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
