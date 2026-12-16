#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes one funny, realistic one-line prediction about the world in 2030
to /output/entry.txt. Gate: UTF-8 text, 1-160 characters, not only
whitespace. Stdlib only; deterministic; no network, no input files.
"""

import os
import sys

LINE = (
    "By 2030, your car will refuse to start until you finish "
    "the software update it downloaded overnight."
)

MAX_CHARS = 160


def main() -> int:
    if not LINE or not LINE.strip():
        print("error: prediction line is empty", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(
            "error: prediction line is %d chars, over the %d cap"
            % (len(LINE), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: prediction line must be a single line", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

    # Read back and verify exactly what was written: same text, no
    # trailing newline added, single line as the gate requires.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    if written != written.strip() or "\n" in written:
        print("error: written text has extra whitespace or newline", file=sys.stderr)
        return 1

    print("wrote %d chars to /output/entry.txt" % len(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
