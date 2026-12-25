"""Pencil Shavings, Cardamom Steam - a Santal 33-inspired kitchen formula.

The amounts below are the recipe itself: the program checks that the
concentrate really totals 10.00 g and that the dilution really is about
18%, then writes the formula card the judge reads.
"""

# (note family, ingredient, grams in the 10 g concentrate)
INGREDIENTS = [
    ("Top", "cardamom oil", 0.35),
    ("Top", "bergamot FCF", 0.25),
    ("Top", "violet leaf absolute, 10% in DPG", 0.20),
    ("Heart", "Hedione", 1.20),
    ("Heart", "beta-ionone", 0.60),
    ("Heart", "methyl ionone", 0.40),
    ("Base", "Sandalore", 2.40),
    ("Base", "Iso E Super", 2.00),
    ("Base", "Virginia cedarwood", 0.90),
    ("Base", "Javanol", 0.70),
    ("Base", "galaxolide", 0.50),
    ("Base", "ambroxan", 0.35),
    ("Base", "rectified birch tar, 10% in DPG", 0.15),
]
ETHANOL_G = 45.6  # perfumer's ethanol, 96%


def formula_text() -> str:
    lines = ["Pencil Shavings, Cardamom Steam (10 g concentrate)"]
    for family in ("Top", "Heart", "Base"):
        parts = [f"{name} {grams:.2f} g"
                 for fam, name, grams in INGREDIENTS if fam == family]
        lines.append(f"{family}: " + "; ".join(parts) + ".")
    lines.append(
        "Dilute: stir into 45.6 g perfumer's ethanol (96%) = 18% eau de "
        "parfum: cardamom-violet sparkle, powdery iris, then creamy "
        "sandalwood, cedar-pencil shavings, a whisper of leather."
    )
    lines.append(
        "Method: dissolve ambroxan in the ethanol first; add base, heart, "
        "then top (0.01 g scale). Macerate 4 weeks, full/dark/sealed, "
        "shaking weekly; strip-test weeks 1, 2, 4 - leather should soften, "
        "not vanish."
    )
    lines.append(
        "Safety: obey each supplier's SDS/IFRA fine-fragrance limit, staying "
        "below the lowest. Patch-test a drop inside the elbow for 24 h; "
        "stop if it itches/reddens. Keep off broken skin; away from eyes, "
        "flames, children. Inspired-by, not the original."
    )
    return "\n".join(lines)


def main() -> None:
    concentrate = sum(grams for _, _, grams in INGREDIENTS)
    assert abs(concentrate - 10.00) < 1e-9, concentrate
    strength = concentrate / (concentrate + ETHANOL_G)
    assert 0.17 < strength < 0.19, strength
    text = formula_text()
    assert 1 <= len(text) <= 1000, len(text)
    for required in ("Top:", "Heart:", "Base:", "Dilute:", "Method:", "Safety:"):
        assert required in text, required
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)
    print(f"\n[{len(text)} characters; concentrate {concentrate:.2f} g; "
          f"strength {strength:.1%}]")


if __name__ == "__main__":
    main()
