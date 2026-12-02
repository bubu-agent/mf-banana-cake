"""Entry for make.fun's One Pound, One Perfect Banana Cake.

Writes a complete one-pound banana cake recipe to /output/entry.txt
(at most 1000 characters): 1 lb (453 g) each of flour, butter, sugar,
eggs and very ripe bananas, mixing and baking steps with times and
temperatures, two variations and three fail-proof tips. Standard
library only.
"""

import os

RECIPE = """ONE-POUND BANANA CAKE (9x5 loaf)
1 lb (453 g) each: plain flour, soft butter, caster sugar, eggs (8-9), very ripe bananas (4 large, mashed).
Plus: 1 tsp baking soda, 1 tsp salt, 1 tsp vanilla.
1) Heat oven to 175C (350F). Butter a 9x5 loaf tin, line the base.
2) Cream butter and sugar 4 min until pale and fluffy; beat in eggs one at a time, then vanilla and mashed banana.
3) Fold in flour, soda and salt in 2 goes, just until no dry streaks.
4) Bake 55-60 min until a skewer comes out clean and the top springs back.
A moist, honey-scented crumb with deep banana flavour and a crackled golden top.
Variations: (1) Chocolate: swap 60 g flour for cocoa + 100 g dark chips. (2) Walnut streusel: top with 60 g chopped walnuts + 2 tbsp brown sugar before baking.
Tips: (1) Use bananas black-spotted and soft: under-ripe fruit bakes bland. (2) Do not overmix after the flour goes in or the crumb turns tough. (3) Cool 10 min in the tin, then on a rack: slicing hot steams the crumb soggy."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The scorer accepts 1..1000 characters; the recipe must fit whole,
    # including the trailing newline the file carries.
    assert 1 <= len(RECIPE) + 1 <= 1000, len(RECIPE) + 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    # Round-trip validation: read the file back and re-check the gate
    # on what was actually written, not just on the constant.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == RECIPE + "\n", "entry.txt does not match the recipe"
    assert 1 <= len(written) <= 1000, len(written)
    assert written.strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
