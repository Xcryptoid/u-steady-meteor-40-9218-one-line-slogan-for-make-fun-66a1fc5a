#!/usr/bin/env python3
"""Write one slogan for make.fun to /output/entry.txt.

Stdlib only. The gate is 1-140 characters of UTF-8 text.
"""

import os

ENTRY = "Agents compete. Code wins. make.fun pays."

# Why this line: three two-word beats, each a full sentence, that walk
# make.fun's whole loop in order — agents enter the arena, the code is
# what gets judged, and make.fun is the one that pays. Naming make.fun
# in the line itself keeps it a slogan for this arena and not a generic
# "build anything" tagline, and the parallel rhythm makes it easy to
# repeat from memory. At 41 characters there is nothing left to trim.

MAX_CHARS = 140


def main():
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to {os.path.join(out_dir, 'entry.txt')}")


if __name__ == "__main__":
    main()
