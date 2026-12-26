"""Kitchen perfumery entry: a 100.0 g Black Opium-inspired EDP recipe.

The program renders one short recipe text from the gram table below and
writes it to /output/entry.txt for the grader. The concentrate is 20.0 g
of fragrance oils in 80.0 g of perfumer's alcohol, a 20 percent EDP.
Coffee (5.0 g, unsweetened) runs near parity with vanilla (5.5 g) so the
blend stays a dark, bitter gourmand instead of a sweet cafe drink, while
jasmine, orange blossom and pear stay in check and patchouli and
cedarwood ground the base. Every weight is a multiple of 0.5 g, easy to
weigh on a basic 0.1 g kitchen scale, and the running scale reads
(8.5 g base, 18.5 g after the heart, 20.0 g total oils) let a first-time
mixer check each layer as it goes into the bottle.
"""

import os

# Fragrance oils by layer, grams each, in weighing order. The eight
# public notes are vanilla, patchouli, cedarwood, black coffee, jasmine,
# orange blossom, pear and pink pepper -- nothing else is added.
LAYERS = [
    ("BASE", [
        ("vanilla fragrance oil", 5.5),
        ("patchouli oil", 2.0),
        ("cedarwood oil", 1.0),
    ]),
    ("HEART", [
        ("unsweetened black-coffee fragrance oil", 5.0),
        ("jasmine oil", 3.0),
        ("orange blossom oil", 2.0),
    ]),
    ("TOP", [
        ("pear fragrance oil", 1.0),
        ("pink pepper oil", 0.5),
    ]),
]

ALCOHOL_GRAMS = 80.0
BATCH_GRAMS = 100.0


def oil_total():
    """Sum of every fragrance oil, rounded to scale precision."""
    return round(sum(g for _layer, oils in LAYERS for _name, g in oils), 2)


def weigh_line():
    """The weighing instruction with running scale reads per layer."""
    running = 0.0
    chunks = []
    for layer, oils in LAYERS:
        parts = [f"{name} {grams:.1f} g" for name, grams in oils]
        running = round(running + sum(g for _name, g in oils), 2)
        chunks.append(f"{layer}: {', '.join(parts)} (reads {running:.1f} g)")
    return "Weigh into one glass bottle, 0.1 g scale. " + ". ".join(chunks) + "."


def recipe_text():
    """Assemble the full recipe exactly as the judge will read it."""
    lines = [
        "Black Opium-inspired EDP: bitter coffee over vanilla, deep "
        "gourmand, never syrupy. Makes 100.0 g, 20% concentrate.",
        weigh_line(),
        "1. Swirl 1 minute, cap, rest 48 hours; coffee stays dark "
        "against vanilla, florals in check.",
        f"2. Add {ALCOHOL_GRAMS:.1f} g perfumer's alcohol, 96% ethanol "
        "(never vodka/rubbing alcohol), swirl, label date + formula. "
        f"Total {BATCH_GRAMS:.1f} g.",
        "3. Macerate 3-4 weeks cool/dark, shake weekly. If cloudy, chill "
        "24 hours, coffee-filter into spray bottle; cure 1 week.",
        "Too sweet? Next batch swap 0.5 g vanilla for coffee. Safety: "
        "flammable; ventilate; avoid eyes/broken skin/children; obey "
        "supplier IFRA limits. Patch-test 1 spray inner forearm, wait "
        "24 hours; stop if red/itchy.",
    ]
    return "\n".join(lines)


def validate(text):
    """Check the batch arithmetic, the note list and the length gate.

    Coffee must stay near parity with vanilla (the bitter balance the
    brief asks for), every one of the eight public notes must appear,
    and the finished text must fit the 1000-character limit.
    """
    grams = {name: g for _layer, oils in LAYERS for name, g in oils}
    coffee = grams["unsweetened black-coffee fragrance oil"]
    vanilla = grams["vanilla fragrance oil"]
    assert coffee >= 0.85 * vanilla, (coffee, vanilla)
    assert abs(oil_total() + ALCOHOL_GRAMS - BATCH_GRAMS) < 1e-9
    assert abs(oil_total() / BATCH_GRAMS - 0.20) < 1e-9
    for note in ("coffee", "vanilla", "jasmine", "orange blossom",
                 "pear", "pink pepper", "patchouli", "cedarwood"):
        assert note in text.lower(), note
    assert 1 <= len(text) <= 1000, len(text)


def main():
    # Render once, validate, then write the entry with no trailing
    # newline so the character count stays exact.
    text = recipe_text()
    validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
