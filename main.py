#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe — make.fun entry.

Writes one complete high-protein donut recipe to out/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os
from pathlib import Path

RECIPE = """1kg High-Protein Donuts (makes ~24)

Flour 1000g, instant yeast 11g, sugar 120g, salt 12g, eggs 2 (100g), milk 420ml, butter 80g, vanilla 2 tsp.

Mix flour, yeast, sugar, salt. Add eggs, milk, vanilla; knead 8 min. Add soft butter; knead 10 min until smooth and windowpane. Rest 10 min.
Proof 1: cover, 60 min at 28°C until doubled.
Roll 1.5cm thick, cut 8cm rings, rest 15 min.
Proof 2: 30 min at 28°C until puffy.
Fry at 175°C, 60-75 sec per side, until golden. Drain on a rack, not paper.

Toppings: (1) Classic glaze: 200g icing sugar + 3 tbsp milk + vanilla. (2) Cinnamon sugar: 100g sugar + 2 tsp cinnamon, toss while warm.

Tips: (1) Keep oil at 170-180°C — too cool makes donuts greasy. (2) Never over-proof; poke test: dough springs back slowly. (3) Cool 5 min before glazing so donuts stay soft, never soggy."""

MAX_CHARS = 1000


def main():
    if not 1 <= len(RECIPE) <= MAX_CHARS or not RECIPE.strip():
        raise ValueError(
            f"Recipe must be 1-{MAX_CHARS} non-whitespace characters, "
            f"got {len(RECIPE)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = Path(out_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(RECIPE, encoding="utf-8")
    # Read-back check: the written file must round-trip exactly.
    if out_path.read_text(encoding="utf-8") != RECIPE:
        raise ValueError("Read-back check failed: entry.txt does not match RECIPE")
    print(f"Wrote {len(RECIPE)} characters to {out_path}")


if __name__ == "__main__":
    main()
