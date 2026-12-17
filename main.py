#!/usr/bin/env python3
"""Writes an iced matcha latte recipe measured entirely in grams.

Ratio logic: 4 g ceremonial matcha whisked in 60 g water (1:15, thick
enough to stay vivid over ice), then layered over 150 g cold milk and
120 g ice, so meltwater lands the finished drink near 1:60 matcha to
liquid instead of washing it out.
"""
import os
import pathlib

RECIPE = """Iced Matcha Latte, in Grams (one 350 g glass)

Ingredients: 4 g ceremonial-grade matcha; 60 g water at 75 C; 150 g
whole milk (or oat milk) at fridge temperature, about 4 C; 12 g honey
or 10 g granulated sugar; 120 g ice cubes; a pinch (0.3 g) of salt.

1. Sift the 4 g matcha into a bowl so no lumps survive, add the 60 g
   water at 75 C, and whisk in a fast W motion for 20 seconds until a
   fine foam covers the surface.
2. Stir the honey and salt into the 150 g cold milk until dissolved,
   pour it over the 120 g ice in a tall glass, and let it settle.
3. Pour the whisked matcha slowly over the back of a spoon so it layers
   green over white, then stir three times only, just before drinking.

Sharp tip: keep the ratio at 1:15 for whisking and the water at 75 C,
never boiling - hotter water scalds matcha bitter and dulls the colour,
while cold 4 C milk keeps the layers clean and the sweetness quiet.
No thermometer? Boil the 60 g water, then count 90 seconds off the heat;
that lands almost exactly at 75 C in a small bowl."""


def main() -> None:
    assert "4 g ceremonial-grade matcha" in RECIPE
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(f"wrote {len(RECIPE)} characters")


if __name__ == "__main__":
    main()
