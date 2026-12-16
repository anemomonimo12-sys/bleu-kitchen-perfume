import os

ENTRY = """Bleu-inspired kitchen perfume (50g)
On a kitchen scale, weigh these essential oils into a glass jar: lemon 1.5g, mint 0.5g (top); grapefruit 1.5g, ginger 1.0g (heart); cedarwood 2.5g, sandalwood 2.0g, incense 1.0g (base). Oils total 10.0g.
Add base first, then heart, then top, swirling after each. Pour in 40.0g perfumer's alcohol (50.0g total), cap tightly and shake 30 seconds. Label it. Macerate 14 days in a cool, dark cupboard, shaking gently once a day for the first week, then leave undisturbed 2 days. If cloudy, pour through a coffee filter into a dark spray bottle; store away from heat and light.
Patch test: dab one spray on your inner forearm, wait 24 hours, and use only if there is no redness or itching; keep off broken skin and out of direct sun on sprayed skin."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
