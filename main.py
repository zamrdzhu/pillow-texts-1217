#!/usr/bin/env python3
"""Write the pillow's midnight text to /output/entry.txt.

Deterministic, standard library only, no network access. The output
directory can be overridden with MAKEFUN_OUTPUT_DIR for local testing;
the grader's default is /output.
"""

import os

# The pillow finally texts back at midnight, timestamp and all: six
# flips in one night is not restlessness, it's a custody dispute over
# which side of it gets slept on.
LINE = (
    "12:00 a.m. — you've flipped me six times tonight; pick a side, "
    "this isn't a custody battle."
)

MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be exactly one line"
    assert LINE.endswith("."), "entry must finish with a period"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
