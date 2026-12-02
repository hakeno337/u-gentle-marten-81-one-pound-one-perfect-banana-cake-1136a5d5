#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes one classic banana cake recipe (max 1000 characters) to
/output/entry.txt. Deterministic: the text is a fixed constant, so every
run writes byte-identical output.
"""

import os

RECIPE = (
    "1 lb (454 g) each: plain flour, soft butter, sugar, eggs (8), "
    "very ripe bananas (4, skins black).\n"
    "Heat oven to 170°C (325°F); grease and line a 23 cm (9 in) round tin.\n"
    "Cream butter and sugar 4 min until pale and fluffy. "
    "Beat in eggs one at a time, then mashed bananas, 1 tsp vanilla. "
    "Fold in flour, 2 tsp baking soda, a pinch of salt, "
    "just until no flour shows.\n"
    "Pour into the tin; bake 55-65 minutes until deep golden, buttery, "
    "smelling of caramelised banana. A skewer in the centre comes out "
    "clean and the top springs back. "
    "Cool 15 minutes in the tin, then on a rack.\n"
    "VARIATIONS: (1) Chocolate swirl - 100 g dark chocolate chips folded "
    "through half the batter. (2) Walnut crumble - 60 g chopped walnuts "
    "and 2 tbsp brown sugar on top before baking.\n"
    "TIPS: (1) Moist crumb - bananas almost black; underripe fruit dries "
    "the cake. (2) Even rise - cream butter and sugar fully; never "
    "overmix once flour is in. (3) Banana flavour - mash bananas with a "
    "fork, leave lumps; a pinch of salt lifts flavour."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
