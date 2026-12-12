#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Excuse Your Wi-Fi Gave.

Writes one line (at most 200 characters) to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.
"""

import os
import sys

# Draft notes
# - The router speaks for itself, first person, a bit shameless.
# - Dropping you to flirt is a confession, not a technical fault.
# - The neighbour's microwave is the classic 2.4 GHz rival.
# - "Blinks at 2.4 GHz" gives the microwave a come-hither detail.
# - 31 devices is the router's real grievance, saved for last.
# - The punchline flips blame back onto the household.
# - Rejected: "it's not you, it's me" — too obvious a breakup line.
# - Rejected: firmware-update excuses, no personality in them.
# - Rejected: blaming the ISP, the router should own the drop.
# - One line, English, no list, exactly as the brief demands.
# - Kept it short so the twist lands on first read.
# - Length checked against the 200-character gate below.
# - Final pass: flirt, rival, grievance, in that order.
# - Revision: 31 devices, not 30; the extra one is the fridge.

LINE = (
    "Sorry, I dropped you to flirt with the microwave next door — "
    "she blinks at 2.4 GHz and never asks me to support 31 devices."
)

CAP = 200


def main() -> int:
    if not (1 <= len(LINE) <= CAP) or not LINE.strip():
        print(f"gate check failed: {len(LINE)} chars, cap {CAP}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
