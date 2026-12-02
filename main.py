#!/usr/bin/env python3
"""Write the One-Pound Banana Cake recipe to /output/entry.txt (stdlib only)."""
import os

RECIPE = """ONE-POUND BANANA CAKE
1 lb (454 g) each: plain flour + 2 tsp baking powder; softened butter; caster sugar; eggs, about 5, beaten; very ripe bananas, about 3, mashed.
Heat oven to 180C (350F, 160C fan). Butter and line a 23 cm round tin.
Cream butter and sugar 4 minutes until pale and fluffy. Beat in eggs gradually, then fold in bananas and flour until just combined.
Bake 55-60 minutes until golden and a skewer comes out clean.
Cool 10 minutes in the tin, then on a rack. Expect a tender moist crumb, caramel-banana aroma, real banana flavour in every bite.
VARIATIONS: Chocolate - swap 60 g flour for cocoa, add 100 g dark chocolate chips. Spiced walnut - add 1 tsp cinnamon, 1/2 tsp nutmeg, 80 g toasted walnuts.
TIPS: Moist crumb - use black-spotted bananas; pale fruit bakes dry. Even rise - cream until pale and doubled; don't open the oven before 45 minutes. Banana flavour - mash bananas with 1 tbsp lemon juice and a pinch of salt; the acid makes the banana taste stronger.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
