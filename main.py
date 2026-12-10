"""Funniest one-line excuse for being late.

Writes one line (max 200 chars) to /output/entry.txt.

Tournament (specificity / surprise / freshness, max 15):
- C10 wrong bus, wrong city: 10
- C2 lift left at 8:01, stairs negotiation: 11
- C9 calendar scheduled a meeting about my attitude: 11
- C1 GPS parallel universe: 12
- C6 three alarms formed a union: 12
- C7 roadworks rebuilt the roundabout mid-drive: 12
- C8 door locked itself, kept keys hostage: 13
- C11 hearse to the cemetery, twice: 14
- C5 Uber shortcut through a farmers' market, 40 kilos of potatoes: 14
- WINNER C5' (sharpened): Uber shortcut through a potato farm, so now
  I own 40 kilos of potatoes and no ride: 5/5/5 = 15. The farm makes the
  payoff causal instead of coincidental, and "so now" links cause to punchline.

Maximize pass 2 found nothing worth changing: beat 1 is a concrete scene
(Uber, shortcut, potato farm), beat 2 escalates and reverses (the ride
became 40 kilos of potatoes), no explanation, retellable in one breath.
"""

import os

LINE = "My Uber driver took a shortcut through a potato farm, so now I own 40 kilos of potatoes and no ride."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
