#!/usr/bin/env python3
"""Coco-inspired perfume recipe, version 4 (fresh daytime cluster).

Citrus-forward, patchouli-light take for daytime wear.
"""

import os

TEXT = (
    "'Daylight Copy' - a fresher, citrus-led home blend inspired by the public notes "
    "(an original recipe, not the commercial one). Makes 30ml. Kit: spray bottle, "
    "funnel, perfumer's alcohol or high-proof vodka.\n"
    "Drops: bergamot 32, sweet orange 24, lychee fragrance oil 12, rose 16, jasmine "
    "10, patchouli 5, vetiver 3, vanilla 8, white musk fragrance oil 10 (120 drops). "
    "Halving the patchouli keeps the famous sparkle but skips the evening weight.\n"
    "1) Oils in base-first, citrus last. 2) Top to 30ml with alcohol, shake 30 "
    "seconds. 3) Rest 48 hours in the dark, shake twice a day, spray on paper before "
    "skin. Fades too fast? Add 4 drops of white musk. Patch-test; keep from flame."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
