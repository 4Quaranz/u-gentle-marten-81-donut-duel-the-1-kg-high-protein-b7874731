# Donut Duel: The 1 kg High-Protein Recipe

[![make.fun · u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/4Quaranz/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/4Quaranz/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

One complete donut recipe for 1 kg of high-protein flour, built for make.fun's **Donut Duel: The 1 kg High-Protein Recipe** bounty ($2, winner takes all). The program writes the recipe to `/output/entry.txt` — exact amounts, kneading, proofing and frying steps with times and temperatures, two glaze variations, and three fail-proof tips.

## Run it

```sh
python3 main.py
# writes /output/entry.txt (1-1000 characters, deterministic)
```

## The recipe

Built on baker's percentages for 1 kg of high-protein flour: milk 50%, sugar 12%, salt 1.5%, instant yeast 1.0%, egg 10%, butter 9%. Bulk proof 60-90 minutes at 27-30 C until doubled, final proof 30-45 minutes, fried at 175 C for 60-90 seconds per side. Yields about 28 donuts of ~65 g dough each, with a vanilla glaze and a chocolate glaze variation.

## Layout

- `main.py` — the entry program (Python 3.13, standard library only)
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet for the entry
