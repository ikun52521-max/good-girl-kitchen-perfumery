"""Kitchen perfumery recipe, written to /output/entry.txt."""

from pathlib import Path

RECIPE = """Good Girl, Inspired - 30g kitchen perfume (not affiliated)
Use cosmetic-grade fragrance oils/extracts only; weigh on 0.01g scale.
Fragrance (5.4g, 18%): almond 0.5g, coffee 0.6g, tuberose 1.0g, jasmine sambac 1.0g, tonka bean 0.9g, cacao 0.6g, vanilla 0.8g.
Base: perfumer's alcohol 23.1g, dipropylene glycol 1.5g.
1) In clean glass beaker, stir fragrance oils into dipropylene glycol until clear; add tonka/cacao/vanilla first, then florals, then almond/coffee.
2) Slowly add alcohol, stir 2 min; funnel into dark glass spray bottle, cap tightly.
3) Macerate 3-4 weeks in cool dark cupboard; shake gently every 2-3 days. Rest 48h after final shake before use. If cloudy, chill 24h and coffee-filter.
Safety: patch-test a drop on inner elbow, wait 24h; stop if red/itchy. External use only; avoid eyes, broken/irritated skin. Flammable - keep from flame/heat, children, pets. Check each oil's IFRA/skin limit; never exceed lowest.
"""


def serve() -> None:
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(f"recipe is {len(RECIPE)} characters, over the 1000 cap")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    serve()
