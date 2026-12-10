recipe = """Soft Vanilla Glazed Donuts (makes 8, ready in 30 minutes)

No frying, no yeast, no waiting - just mix, bake and glaze tonight.

Dough: 200 g plain flour, 100 g sugar, 1 tsp baking powder, 1/2 tsp salt, 1 egg, 120 ml milk, 40 g melted butter, 1 tsp vanilla, 1/4 tsp nutmeg.

Glaze: 120 g icing sugar, 2 tbsp milk, 1/2 tsp vanilla, sprinkles.

1. Heat oven to 180 C (350 F). Grease a donut pan.
2. Whisk flour, sugar, baking powder, salt and nutmeg.
3. In another bowl whisk egg, milk, butter and vanilla.
4. Stir wet into dry until just smooth; stop as soon as no flour shows, or the donuts turn tough.
5. Spoon into the pan, filling each ring 3/4 full.
6. Bake 10-12 minutes until springy and golden; a toothpick should come out clean.
7. Cool 5 minutes in the pan, then on a rack.
8. Whisk the glaze until smooth, dip each donut, add sprinkles, and set 10 minutes. Best eaten warm.
"""

with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(recipe.strip() + '\n')
