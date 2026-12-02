#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun entry, Account B.

Writes one complete fried rice recipe to entry.txt: exact sauce amounts,
protein, vegetables, egg and aromatics, step-by-step cooking with times
and heat, two variation ideas, and three tips for grains that stay
separate, smoky and never soggy. Deterministic, standard library only.

The upgrade is miso butter whisked into the sauce: it gives the rice a
deep savoury richness no plain soy-and-egg recipe reaches, while the
wok technique — sauce poured around the edges, rice pressed flat to
char — keeps every grain separate.
"""

import os
import sys

# The recipe, kept as one section per line so it stays readable here
# and in entry.txt. The gate is 1-1000 characters of plain text.
SECTIONS = [
    "Miso-Butter Smoky Fried Rice (serves 2)",
    "Sauce: 2 tbsp soy, 1 tbsp oyster sauce, 1 tbsp white miso, "
    "1 tsp sesame oil, 1 tsp chilli crisp, 1 tsp honey, "
    "1 tbsp soft butter.",
    "Fry 150g diced chicken in 1 tbsp oil on high heat, 3 min; set "
    "aside. Same wok: 3 cloves garlic, 1 thumb ginger, 2 spring "
    "onions, 30 sec. Push aside; scramble 2 eggs, 1 min. Add 400g "
    "cold day-old rice; fry 3 min on high, pressing flat so grains "
    "crisp. Pour sauce around the edges; toss 2 min. Fold in chicken "
    "and 100g peas and sweetcorn, 1 min.",
    "Variations: swap chicken for prawns and add lime; or go "
    "vegetarian with mushrooms and extra chilli crisp.",
    "Tips: use cold day-old rice; keep the wok smoking hot and never "
    "crowd it; let the rice sit untouched 30 sec between tosses so it "
    "chars instead of steaming.",
]

LIMIT_CHARS = 1000

# Every part the judge's brief requires, checked by keyword.
REQUIRED_PARTS = [
    "Sauce:", "chicken", "eggs", "garlic", "ginger",
    "Variations:", "Tips:",
]


def build_recipe():
    """Join the sections into the full recipe text."""
    return "\n".join(section.strip() for section in SECTIONS)


def check(text):
    """Raise if the recipe fails the gate or is missing a required part."""
    problems = []
    if not text.strip():
        problems.append("entry is empty")
    if len(text) > LIMIT_CHARS:
        problems.append(f"entry is {len(text)} chars, over {LIMIT_CHARS}")
    for part in REQUIRED_PARTS:
        if part not in text:
            problems.append(f"entry is missing its {part!r} part")
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))


def emit(text):
    """Write the checked recipe to entry.txt and return its path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    return target


def main():
    recipe = build_recipe()
    check(recipe)
    target = emit(recipe)
    print(f"{target}: {len(recipe)} chars, {len(recipe.splitlines())} lines")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
