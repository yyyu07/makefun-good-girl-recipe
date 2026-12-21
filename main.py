#!/usr/bin/env python3
"""Good Girl, Inspired: A Kitchen Perfumery Recipe (DIY, inspired-by)."""
import os

RECIPE = """Good Girl, Inspired - DIY Perfume 30ml (~15%)
Inspired-by notes: almond, coffee, tuberose, jasmine sambac,
tonka bean, cacao, vanilla. Not original.
Weigh (0.01g scale); aromatics as 10% dilutions in DPG:
Perfumer's alcohol 96%: 25.50g
Almond (benzaldehyde): 0.45g | Coffee CO2: 0.60g
Tuberose absolute: 0.90g | Jasmine sambac absolute: 0.75g
Tonka bean absolute: 0.90g | Cacao absolute: 0.45g
Vanilla absolute: 0.45g | Total fragrance: 4.50g
Beginner method:
1. Sanitise bottle; ventilate, no flame, wear gloves.
2. Add tonka, cacao, vanilla, then tuberose, jasmine, then
coffee, almond. Swirl 1 min.
3. Add alcohol slowly, cap, shake 30 sec.
4. Maceration: dark, cool 14 days; shake daily.
5. Chill 24h, filter (coffee paper), rebottle.
Curing time: 7 more days (21 total). Coffee softens;
florals and tonka round into a warm dry-down.
Patch-test safety: dab inner elbow, wait 24h; stop if
redness/itching/burning. Avoid broken skin, face, eyes.
Keep from children/pets. Personal use only.
"""


def main():
    print(RECIPE, end="")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "recipe.txt"), "w", encoding="utf-8") as f:
            f.write(RECIPE)


if __name__ == "__main__":
    main()
