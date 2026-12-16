import os

# Formula in grams: 10.0g essential oils + 40.0g perfumer's alcohol = 50.0g.
# Woody base leads; mint stays low so it lifts the citrus without dominating.
OILS = [
    ("lemon", 1.6, "top"),
    ("mint", 0.4, "top"),
    ("grapefruit", 1.4, "heart"),
    ("ginger", 0.8, "heart"),
    ("cedarwood", 2.8, "base"),
    ("sandalwood", 2.0, "base"),
    ("incense", 1.0, "base"),
]
ALCOHOL_G = 40.0

TITLE = "Bleu-inspired kitchen perfume (50g, 20% oils)"
WEIGH = (
    "Weigh on a kitchen scale into a clean glass jar: lemon 1.6g, mint 0.4g "
    "(bright top); grapefruit 1.4g, ginger 0.8g (spiced heart); cedarwood "
    "2.8g, sandalwood 2.0g, incense 1.0g (dry woody base). Oils total 10.0g "
    "— keep mint low so it lifts, not dominates."
)
MIX = (
    "Add base, then heart, then top, swirling 10 seconds after each layer. "
    "Pour in 40.0g perfumer's alcohol (50.0g total), cap, shake 30 seconds "
    "and label with the date. Macerate 14 days cool and dark, shaking gently "
    "daily for week one, then rest undisturbed. Chill overnight, "
    "coffee-filter if cloudy into a dark spray bottle, and store away from "
    "heat and light."
)
PATCH = (
    "Patch test: spray inner forearm once, wait 24 hours, and use only if "
    "no redness or itching; avoid broken skin and sun on sprayed skin."
)

ENTRY = "\n".join([TITLE, WEIGH, MIX, PATCH])


def validate(entry):
    oils_total = sum(grams for _, grams, _ in OILS)
    assert abs(oils_total - 10.0) < 1e-9, oils_total
    assert abs(oils_total + ALCOHOL_G - 50.0) < 1e-9
    assert 700 <= len(entry) <= 795, len(entry)
    lowered = entry.lower()
    for name, grams, _ in OILS:
        assert f"{name} {grams:.1f}g" in lowered, name
    for required in ("macerate", "patch test", "perfumer's alcohol"):
        assert required in lowered, required
    assert lowered.rstrip().endswith("sprayed skin.")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
