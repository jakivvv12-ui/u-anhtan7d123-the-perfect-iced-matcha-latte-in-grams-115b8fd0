import os

TEXT = """Iced Matcha Latte
4g ceremonial matcha, 50g water, 160g cold milk, 12g sweetener (honey).
1. Sift matcha into a bowl, add water, whisk in an M motion for 20 seconds until smooth and frothy.
2. Fill a glass with ice, add milk, stir in sweetener.
3. Pour matcha slowly over a spoon onto the ice to layer on top. Stir before drinking.
Tip: Whisk with 75°C water; hotter water makes ceremonial matcha bitter."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
