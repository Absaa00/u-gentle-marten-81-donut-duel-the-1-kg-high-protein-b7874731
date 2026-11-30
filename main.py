#!/usr/bin/env python3
"""Donut Duel entry: one complete 1 kg high-protein donut recipe.

Writes the recipe to /output/entry.txt (UTF-8). Deterministic, no network,
no randomness, no input: two runs produce byte-identical output.
"""

import os

RECIPE = """1 kg High-Protein Donuts — Pillowy, Golden, Fail-Proof
INGREDIENTS: high-protein flour 1,000 g; instant yeast 11 g (1 tbsp); sugar 120 g (8 tbsp); eggs 4 (about 200 g); warm milk 400 ml (37°C); butter 100 g; salt 10 g (2 tsp).
KNEAD: mix flour, yeast, sugar, salt; add eggs and milk; knead 10 min; add butter; knead 10 min more until smooth, elastic, passes the windowpane test.
PROOF: cover; rest 60 min at 27°C until doubled; shape into 20 donuts; proof again 30 min.
FRY: oil at 175°C; fry 2 min per side until golden brown; drain on a wire rack.
TOPPINGS: (1) Sugar glaze: 150 g icing sugar + 3 tbsp milk + 1 tsp vanilla. (2) Chocolate: 150 g melted dark chocolate + 1 tbsp butter.
TIPS: (1) Hold oil at 175°C — hotter burns the outside and leaves the inside raw; cooler makes donuts soak up oil. (2) Do not over-proof: press the dough — if it springs back slowly, it is ready to fry. (3) Store in a sealed container while still warm so they stay soft."""


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(f"recipe must be 1-1000 chars, got {len(RECIPE)}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"wrote {path}: {len(RECIPE)} chars")


if __name__ == "__main__":
    main()
