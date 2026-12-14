#!/usr/bin/env python3
"""Coco-inspired perfume recipe, version 3 (rollerball oil cluster).

Alcohol-free version in fractionated coconut oil.
"""

import os

TEXT = (
    "'Pocket Mademoiselle' - an alcohol-free rollerball inspired by the public notes, "
    "not the original formula. Makes one 10ml rollerball. Kit: 10ml roller bottle, "
    "fractionated coconut oil, essential/fragrance oils.\n"
    "Drops into the bottle: white musk fragrance oil 8, vanilla 8, patchouli 6, "
    "vetiver 2, rose 14, jasmine 10, lychee fragrance oil 6, bergamot 16, sweet "
    "orange 12 (82 drops). Oil carries citrus softly, so the orange leads and the "
    "rose arrives a minute later - that delay is the charm.\n"
    "1) Add base to top in the order listed. 2) Fill with coconut oil, click the "
    "roller in, roll between palms one minute. 3) Rest overnight, then use on pulse "
    "points. Too faint? Add 6 more drops of bergamot. Patch-test first."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
