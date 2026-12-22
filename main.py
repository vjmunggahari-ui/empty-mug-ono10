#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters.

The mug texts like a colleague who has sent one polite follow-up too
many: per its last refill at 9:04 a.m. it is still empty, and without
a 3 p.m. refill it resigns as a mug and accepts a new role holding
pens. Writes the text to entry.txt in $MAKEFUN_OUTPUT_DIR if set,
else /output.
"""

import os
import sys

LINE = (
    "Per my last refill (9:04 a.m.): still empty. Refill by 3 p.m. "
    "or I resign as your mug and accept my new role: holding pens."
)


def main():
    assert 1 <= len(LINE) <= 160 and LINE.strip() and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
