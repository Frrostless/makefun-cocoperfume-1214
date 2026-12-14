#!/usr/bin/env python3
"""Coco-inspired perfume recipe, version 1 (drops, champion).

An original inspired-by blend from the public notes, not the
commercial formula. Drops a beginner can count, 3-day rest, and
two adjustment knobs. Under the 800-character gate.
"""

import os

TEXT = (
    "'Sicilian Dawn' - an inspired-by blend, not the original. Makes 30ml at about "
    "15%. You need: 30ml spray bottle, small funnel, perfumer's alcohol (or "
    "high-proof vodka), essential/fragrance oils.\n"
    "Drops: bergamot 24, sweet orange 18, rose 20, jasmine 14, lychee fragrance oil 8, "
    "patchouli 10, vetiver 4, vanilla 12, white musk fragrance oil 10 (120 drops, "
    "about 6ml). The lychee is the bridge: it carries the citrus sparkle into the rose.\n"
    "1) Add oils base-first (musk to citrus) into the bottle. 2) Top up to 30ml with "
    "alcohol, cap, shake 30 seconds. 3) Rest 3 days in a dark cupboard, shake daily; "
    "test on paper. Too sharp? Add 4 drops vanilla. Too sweet? Add 4 drops bergamot. "
    "Patch-test on skin first; keep away from flame."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
