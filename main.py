#!/usr/bin/env python3
"""Write the Madam Moiselle DIY perfume recipe to /output/entry.txt.

A short 'inspired by' recreation of the scent from its public notes:
top orange, mandarin, bergamot, orange blossom; heart Turkish rose,
jasmine, ylang ylang, mimosa; base patchouli, white musk, vanilla,
vetiver, tonka, opoponax. Ingredients, proportions, maceration steps
and safety notes in one 278-character text.
"""

import os

# Proportions are drops of essential oil / absolute per 100 ml alcohol.
RECIPE = (
    "Mix 100ml perfumer alcohol, 8 orange, 6 bergamot, 4 mandarin, "
    "3 orange blossom; add 5 Turkish rose, 4 jasmine, 3 ylang ylang, "
    "2 mimosa; 4 patchouli, 3 vanilla, 2 vetiver, 2 tonka, 1 opoponax, "
    "3 musk. Macerate 4 weeks, shake weekly, filter, rest 48h. "
    "Patch-test; keep from flame."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
