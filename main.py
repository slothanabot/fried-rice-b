#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun entry (Account B).

Writes one complete fried rice recipe to entry.txt: exact sauce amounts,
protein, vegetables, egg and aromatics, step-by-step cooking with times
and heat, two variations, and three tips for separate, smoky, never-soggy
grains. Stdlib only; deterministic output.
"""

import os
import sys

# The recipe, written as a list of lines so the file stays readable here
# and is joined with newlines at write time. 725 characters in total.
RECIPE_LINES = [
    "Smoky Garlic-Chilli Fried Rice (serves 2)",
    "Sauce: 2 tbsp soy, 1 tbsp oyster sauce, 1 tsp sesame oil, "
    "1 tsp chilli crisp, pinch of sugar.",
    "Fry 150g diced chicken in 1 tbsp oil on high heat, 3 min; set aside. "
    "Same wok: 3 cloves garlic, 1 chilli, 2 spring onions, 30 sec. "
    "Push aside; scramble 2 eggs, 1 min. Add 400g cold day-old rice; fry "
    "3 min on high, pressing flat so grains crisp. Pour sauce around the "
    "edges; toss 2 min. Fold in chicken, 100g peas and carrots, 1 min.",
    "Variations: swap chicken for prawns and add lime; or go vegetarian "
    "with tofu and extra chilli crisp.",
    "Tips: use cold day-old rice; keep the wok smoking hot and never crowd "
    "it; let the rice sit untouched 30 sec between tosses so it chars "
    "instead of steaming.",
]

MAX_CHARS = 1000


def build_recipe() -> str:
    """Join the recipe lines; each line is one complete thought."""
    return "\n".join(RECIPE_LINES)


def main() -> int:
    text = build_recipe()

    # Verify step: the gate is 1-1000 chars of non-blank UTF-8 text, and
    # the judge needs a complete recipe — sauce, protein, veg, egg,
    # aromatics, timed steps, two variations, three tips. Check the parts
    # are all present, not just the length.
    if not text.strip():
        raise SystemExit("entry is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    required = ["Sauce:", "chicken", "eggs", "garlic", "Variations:", "Tips:"]
    for part in required:
        if part not in text:
            raise SystemExit(f"entry is missing its {part!r} section")

    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"wrote {path}: {len(text)} chars, {len(text.splitlines())} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
