"""Write the Paris Weekend perfume recipe to /output/entry.txt.

The fresh idea is reverse layering for a beginner: the base goes in
first so patchouli and musk anchor the bottle, the heart follows with
lychee as a bright bridge that keeps May rose from turning powdery,
and the citrus top goes in last so it stays sparkling. One overnight
rest replaces long maceration, then a paper-strip test and a single
corrective drop tune the blend in one afternoon.
"""

import os

RECIPE = (
    "Paris Weekend, inspired by Coco Mademoiselle (10 ml spray)\n"
    "You need: a 10 ml spray bottle, 8 ml perfumer's alcohol (or plain "
    "high-proof vodka), cosmetic-grade fragrance oils, a teaspoon.\n"
    "1) Base first: patchouli 4 drops, white musk 4, vanilla 3, "
    "vetiver 2. Swirl 20 seconds; this anchors the dry-down.\n"
    "2) Heart: May rose 5, jasmine 4, lychee 3. Lychee is the bridge, "
    "keeping the rose bright, not powdery.\n"
    "3) Top last: Sicilian orange 6, bergamot 4. Cap, shake 30 seconds.\n"
    "4) Rest overnight in a dark cupboard, shake once, spray a paper "
    "strip. Too sharp? Add 1 drop vanilla. Too sweet? 1 drop bergamot.\n"
    "It opens sparkling citrus, blooms rose-jasmine, then dries to "
    "clean patchouli-musk. Patch-test first; never wear oils neat."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 800
    for note in (
        "Sicilian orange",
        "bergamot",
        "May rose",
        "jasmine",
        "lychee",
        "patchouli",
        "vetiver",
        "vanilla",
        "white musk",
    ):
        assert note in RECIPE, note
    # Layer order is the recipe's idea: base, heart, then top last.
    assert RECIPE.index("Base first") < RECIPE.index("Heart:")
    assert RECIPE.index("Heart:") < RECIPE.index("Top last")
    assert "Rest overnight" in RECIPE
    assert "Patch-test" in RECIPE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
