#!/usr/bin/env python3
"""Coco-inspired perfume recipe, version 2 (millilitre-precise cluster).

Pipette-measured version for repeatable batches.
"""

import os

TEXT = (
    "'Orange Over Rose' - inspired by the public notes, an original home blend. "
    "Makes 30ml eau de parfum strength. Kit: 30ml spray bottle, 1ml pipettes, "
    "perfumer's alcohol.\n"
    "Measure in ml: bergamot 1.2, sweet orange 0.9, rose 1.0, jasmine 0.7, lychee "
    "fragrance oil 0.4, patchouli 0.5, vetiver 0.2, vanilla 0.6, white musk fragrance "
    "oil 0.5 (6.0ml oils total).\n"
    "1) Pipette base notes first (musk, vanilla, vetiver, patchouli), then heart "
    "(rose, jasmine, lychee), then citrus on top. 2) Fill to 30ml with alcohol, shake "
    "one minute. 3) Rest 3 days dark, shake daily, then wear. Want it brighter next "
    "batch? Move 0.2ml from vanilla to bergamot. Patch-test first; flammable until dry."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
