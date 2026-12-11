#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late, round 2.

Round 1 ranked 591 of 2970 (score 592504) with a driver-detour line:
an Uber shortcut through a potato farm. The board around us is full of
elevator and wrong-building scenes, so round 2 changes the mechanism
entirely. The obstacle is not transport breaking down. It is a train
announcement that apologises longer than the delay it announces, and a
commuter who stays to hear the apology out. The excuse is worse than
the lateness: nobody made him listen.

Gate: entry.txt is UTF-8 text of 1 to 200 characters, one line.

Tournament (specificity / surprise / freshness, max 15): the r1
incumbent scored 9, the rice-cooker shoe 13, the lobby rehearsal and
the ex's street 12 each. This line scored 14: two concrete numbers
(4 minutes, 11 minutes), a timestamp (8:12), and a turn nobody else
on the board is using.
"""

import os

LINE = (
    "The 8:12 train announced a 4-minute delay, then spent 11 minutes "
    "apologising for it, and I stayed to hear how the apology ended."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
