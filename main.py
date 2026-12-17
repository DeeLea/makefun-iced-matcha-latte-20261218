"""Perfect Iced Matcha Latte in Grams.

Writes the recipe to /output/entry.txt and prints the same text.
Deterministic: no input, randomness, network, or time is used.
"""

from pathlib import Path

RECIPE = """Perfect Iced Matcha Latte (1 glass, about 350 g with ice)

Ingredients
- 4 g ceremonial-grade matcha
- 60 g water, at 75 C (167 F)
- 170 g cold milk (dairy or oat)
- 12 g honey, agave, or simple syrup
- 100 g ice cubes

Method
1. Sift the matcha into a bowl so no clumps survive.
2. Add the 75 C water and whisk briskly in a fast M/W motion for
   20-30 seconds, until smooth and lightly frothy.
3. Stir the sweetener into the cold milk in a tall glass.
4. Add the ice, then pour the whisked matcha slowly over the back
   of a spoon so it layers on top of the milk.
5. Stir once, then drink while the layers are still cold and distinct.

Tip
Keep the water at 75 C, never boiling: water above about 85 C makes
ceremonial matcha bitter and dull, while 75 C keeps it sweet and vivid.
The balance to remember is 4 g matcha : 60 g water : 170 g milk.
For a stronger glass, raise the matcha to 5 g; do not add more water,
or the layers turn thin and watery.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE, encoding="utf-8")
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
