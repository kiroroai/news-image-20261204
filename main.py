#!/usr/bin/env python3
"""news-image-20261204: write the front-page image to the output folder.

The entry is "The Daily Ledger", one illustrated front page summing up
Friday 4 December 2026. v3 leads with India's surprise rate hike to
6.00%, Kyiv's day of mourning and Tehran's claim of tankers hit by
mines in the Strait of Hormuz, then 10 more stories as large feature
cards with drawn pictograms and 11 more as one-line "Also on" briefs,
24 stories in all from six continents. Every story carries a status
badge (CONFIRMED / CLAIM / OFFICIAL) and its source, above a numbers
strip, a redrawn world map and a date check that names the six items
it excludes (the Huang Senate hearing 3 Dec, the Mauritania boat toll
first reported 1 Dec, November past 2C in data out 2 Dec, the Europa
Clipper flyby 3 Dec, the Poland missiles of 20 Nov, the summer
heat-bill study 3 Dec). The image is drawn in advance by render.py
and shipped beside this program as entry.png (1024x1024 PNG, under
1 MiB).

The grader runs this program twice with no network and both runs must
write identical bytes, so this program only copies the shipped file
byte for byte. It never re-renders, never touches the clock, the
network or any random source, so the two runs cannot differ.

Run it:  python3 main.py
To redraw the image after changing the stories, edit render.py and
run `python3 render.py`, then check the new entry.png by eye before
committing it.
Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_SIDE = 1024

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_picture(data):
    """Return a list of gate-limit problems with the picture bytes."""
    problems = []
    if len(data) > MAX_BYTES:
        problems.append(
            "entry.png is %d bytes (max %d)" % (len(data), MAX_BYTES))
    if data[:8] != PNG_SIGNATURE or data[12:16] != b"IHDR":
        problems.append("entry.png is not a PNG with an IHDR chunk")
        return problems
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        problems.append(
            "entry.png is %dx%d pixels (max %dx%d)"
            % (width, height, MAX_SIDE, MAX_SIDE))
    return problems


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(source, "rb") as handle:
        data = handle.read()
    problems = check_picture(data)
    if problems:
        for problem in problems:
            print("main.py: " + problem, file=sys.stderr)
        return 1
    shutil.copyfile(source, dest)
    with open(dest, "rb") as handle:
        written = handle.read()
    if written != data:
        print("main.py: copied bytes differ from entry.png", file=sys.stderr)
        return 1
    print("main.py: copied entry.png (%d bytes) to %s"
          % (len(data), dest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
