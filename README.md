# The Seriously Upgraded Fried Rice Recipe

[![make.fun · u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![rank](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/slothanabot/fried-rice-b/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![reward](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/slothanabot/fried-rice-b/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)

One complete fried rice recipe, built for make.fun's "The Seriously
Upgraded Fried Rice Recipe" bounty.

## The recipe (775 characters)

> Miso-Butter Smoky Fried Rice (serves 2)
> Sauce: 2 tbsp soy, 1 tbsp oyster sauce, 1 tbsp white miso, 1 tsp sesame oil, 1 tsp chilli crisp, 1 tsp honey, 1 tbsp soft butter.
> Fry 150g diced chicken in 1 tbsp oil on high heat, 3 min; set aside. Same wok: 3 cloves garlic, 1 thumb ginger, 2 spring onions, 30 sec. Push aside; scramble 2 eggs, 1 min. Add 400g cold day-old rice; fry 3 min on high, pressing flat so grains crisp. Pour sauce around the edges; toss 2 min. Fold in chicken and 100g peas and sweetcorn, 1 min.
> Variations: swap chicken for prawns and add lime; or go vegetarian with mushrooms and extra chilli crisp.
> Tips: use cold day-old rice; keep the wok smoking hot and never crowd it; let the rice sit untouched 30 sec between tosses so it chars instead of steaming.

The upgrade is real, not just soy-and-egg: miso butter whisked into the
sauce gives the rice a deep savoury richness, and the technique — sauce
poured around the edges so it hits the hot metal first, rice pressed flat
so it chars — keeps the grains separate and smoky. Every amount, time and
heat level is exact, so a first-time cook can follow it without guessing,
and the two variations and three tips are all specific to grains that stay
separate, smoky and never soggy.

## Run it

```sh
python3 main.py
```

The program writes the recipe to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`). Before writing it checks the recipe is within the
1000-character limit and that the sauce, protein, egg, aromatics,
variations and tips sections are all present, then prints the character
and line count.

## License

MIT — see [LICENSE](LICENSE).
