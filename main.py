"""The 2 AM Three-Ingredient Snack: Crispy Cheese Rice Pancake.

Writes the recipe to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
Exactly three ingredients, one bowl, one pan, about seven minutes.
"""

import os

RECIPE = """Crispy Cheese Rice Pancake

Ingredients (exactly 3):
1. 1 cup leftover cooked rice, cold
2. 1 egg
3. A big handful of shredded cheese

Steps:
1. Mash rice, egg and cheese in a bowl until every grain is coated.
2. Press it thin into a hot nonstick pan, like a pancake. The cheese brings its own fat, so no oil needed.
3. Leave it alone 3-4 minutes, until the edges turn lacy, deep golden and crisp.
4. Flip once, 1 more minute, then fold it like a taco and eat.

Crisp cheesy edges, chewy middle, proper cheese pull. One bowl, one pan, seven minutes, back to bed happy.
"""


def main() -> None:
    assert 1 <= len(RECIPE) <= 600  # the gate's character cap
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
