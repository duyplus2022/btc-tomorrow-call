#!/usr/bin/env python3
"""Entry program for the Make.fun bounty "BTC Tomorrow: Sharpest Price Call Wins".

Writes the price call text to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default output directory: /output).
"""

import os
import sys

ENTRY_TEXT = (
    "Tomorrow (Dec 9), BTC falls from $46,950 to $44,200 as the 19:00 UTC "
    "FOMC 25 bps hike to 4.00%-4.25% lands with a hawkish 2027 dot plot and "
    "no reassurance from Chair Warsh, lifting real yields and draining thin "
    "spot bids. Invalidation: an hourly close above $49,200 on Binance BTCUSDT."
)

MIN_CHARS = 1
MAX_CHARS = 2000


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)

    # Read the file back and confirm what landed on disk is exactly the
    # intended text: a silent truncation or encoding surprise must fail
    # the run rather than submit a corrupted entry.
    with open(entry_path, "r", encoding="utf-8", newline="") as fh:
        written_text = fh.read()
    if written_text != ENTRY_TEXT:
        print(
            "error: entry.txt on disk does not match the intended text",
            file=sys.stderr,
        )
        return 1

    char_count = len(ENTRY_TEXT)
    if not (MIN_CHARS <= char_count <= MAX_CHARS):
        print(
            f"error: entry text is {char_count} characters, "
            f"outside the allowed range {MIN_CHARS}..{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {entry_path} ({char_count} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
