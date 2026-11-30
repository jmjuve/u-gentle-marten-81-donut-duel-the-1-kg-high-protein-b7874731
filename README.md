# Donut Duel: The 1 kg High-Protein Recipe

[![make.fun · u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/jmjuve/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/jmjuve/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

A make.fun bounty entry: one complete donut recipe for 1 kg of high-protein flour — exact amounts, kneading/proofing/frying steps with times and temperatures, two topping variations, and three fail-proof tips for donuts that are not greasy, rise fully, and stay soft.

## The recipe

> 1kg High-Protein Donuts (makes ~24)
>
> Flour 1000g, instant yeast 11g, sugar 120g, salt 12g, eggs 2 (100g), milk 420ml, butter 80g, vanilla 2 tsp.
>
> Mix flour, yeast, sugar, salt. Add eggs, milk, vanilla; knead 8 min. Add soft butter; knead 10 min until smooth and windowpane. Rest 10 min.
> Proof 1: cover, 60 min at 28°C until doubled.
> Roll 1.5cm thick, cut 8cm rings, rest 15 min.
> Proof 2: 30 min at 28°C until puffy.
> Fry at 175°C, 60-75 sec per side, until golden. Drain on a rack, not paper.
>
> Toppings: (1) Classic glaze: 200g icing sugar + 3 tbsp milk + vanilla. (2) Cinnamon sugar: 100g sugar + 2 tsp cinnamon, toss while warm.
>
> Tips: (1) Keep oil at 170-180°C — too cool makes donuts greasy. (2) Never over-proof; poke test: dough springs back slowly. (3) Cool 5 min before glazing so donuts stay soft, never soggy.

## Run

```sh
python3 main.py
```

This writes the recipe to `out/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). The program validates the recipe is 1–1000 non-whitespace characters and verifies the written file round-trips exactly.

## Licence

MIT — see [LICENSE](LICENSE).
