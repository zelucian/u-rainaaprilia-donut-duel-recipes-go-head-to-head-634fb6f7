#!/usr/bin/env python3
"""Write one donut recipe to entry.txt in the output directory."""
import os
from pathlib import Path

RECIPE = """Brown-Butter Orange-Cardamom Donuts (10)
Dough: 300g bread flour, 160g milk, 40g sugar, 5g salt, 5g instant yeast, 1 egg (50g), 45g butter, 2tsp orange zest, 1tsp cardamom, 1tsp vanilla, frying oil.
Glaze: 150g icing sugar, 30g orange juice, 15g honey, pinch salt, 1/2tsp orange zest.
1. Melt butter on medium, swirling 3-4min till amber and nutty; cool 5min, use all brown bits.
2. Warm milk to 36C. Stir dry ingredients; add milk, egg, vanilla, zest, brown butter.
3. Mix, rest 10min, knead 8-10min till smooth, elastic, slightly tacky, stretching thin without tearing; no extra flour.
4. Cover, rise 60-75min till doubled.
5. Roll 1.2cm thick; cut 8cm rounds, 3cm holes (reroll scraps once). On floured parchment squares, cover, proof 30-40min till puffy and jiggly.
6. Heat 5cm oil to 175C. Fry 2-3 at a time, 60-75sec per side (holes 30sec), till deep golden, keeping 170-180C; drain on rack 2min.
7. Whisk glaze smooth and thick. Dip warm tops once, drip off excess, set 10min. Eat same day.
"""

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")

if __name__ == "__main__":
    main()
