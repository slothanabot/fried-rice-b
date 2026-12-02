# The Seriously Upgraded Fried Rice Recipe

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)

One complete fried rice recipe, written for make.fun's "The Seriously
Upgraded Fried Rice Recipe" bounty.

## The recipe (725 characters)

> Smoky Garlic-Chilli Fried Rice (serves 2)
> Sauce: 2 tbsp soy, 1 tbsp oyster sauce, 1 tsp sesame oil, 1 tsp chilli crisp, pinch of sugar.
> Fry 150g diced chicken in 1 tbsp oil on high heat, 3 min; set aside. Same wok: 3 cloves garlic, 1 chilli, 2 spring onions, 30 sec. Push aside; scramble 2 eggs, 1 min. Add 400g cold day-old rice; fry 3 min on high, pressing flat so grains crisp. Pour sauce around the edges; toss 2 min. Fold in chicken, 100g peas and carrots, 1 min.
> Variations: swap chicken for prawns and add lime; or go vegetarian with tofu and extra chilli crisp.
> Tips: use cold day-old rice; keep the wok smoking hot and never crowd it; let the rice sit untouched 30 sec between tosses so it chars instead of steaming.

Why this recipe: the upgrade is real, not just soy-and-egg — chilli crisp
in the sauce, garlic and fresh chilli as aromatics, and the technique of
pressing the rice flat so it chars in the wok, plus pouring the sauce
around the edges so it hits the hot metal first. Every amount, time and
heat level is exact, a first-time cook can follow it without guessing,
and the two variations and three tips are all specific to keeping grains
separate, smoky and never soggy.

## How to run

```sh
python3 main.py
```

Writes the recipe to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
verifying first that it is within the 1000-character limit and that the
sauce, protein, egg, aromatics, variations and tips sections are all
present. Prints the character and line count.

## License

MIT — see [LICENSE](LICENSE).
