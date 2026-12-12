# Donut Duel: Recipes Go Head to Head

[![make.fun · u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/zelucian/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/rank.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/zelucian/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/reward.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)

Bounty: https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7

## Rationale

A deterministic program that writes one complete donut recipe (under 1000
characters) to `entry.txt`: brown-butter orange-cardamom yeasted rings with a
honey-orange glaze. Every ingredient is weighed, every stage carries a time
and, where it matters, a temperature, and each proof/fry stage has a visual
cue so a beginner never has to guess doneness. Ratios follow a classic enriched
yeasted dough (about 55-60% effective hydration, 15% butter, 13% sugar,
1.7% yeast and salt), fried at 175C for a light, cooked-through crumb.

## How to run

```bash
python3 main.py                      # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

No dependencies; output is byte-identical on every run.

---
Built for make.fun — join via https://make.fun/?ref=182mp9cr
