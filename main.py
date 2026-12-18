"""Kitchen perfume inspired by Libre's public notes, for one 10 g bottle."""

import os

LINES = [
    "Libre-inspired kitchen perfume (one 10 g bottle)",
    "Top: lavender oil 0.50 g, mandarin oil 0.30 g,",
    "blackcurrant bud absolute 0.10 g, petitgrain oil 0.20 g.",
    "Heart: lavender oil 0.40 g, orange blossom absolute 0.25 g,",
    "jasmine absolute 0.15 g.",
    "Base: synthetic musk 0.30 g, vanilla absolute 0.20 g,",
    "cedarwood oil 0.15 g, ambergris-style accord 0.05 g.",
    "Perfumer's alcohol 7.40 g.",
    "Method: weigh the base, heart, then top notes into the bottle,",
    "add the alcohol, cap, and shake for 30 seconds.",
    "Macerate 14 days in a dark, cool cupboard, shaking daily",
    "for the first week; chill 2 hours, then coffee-filter if cloudy.",
    "Patch test: dab one drop on the inner elbow, wait 24 hours,",
    "and skip wearing it if redness or itching appears.",
    "An original inspired-by blend, not the proprietary formula.",
]

GRAMS = [0.50, 0.30, 0.10, 0.20, 0.40, 0.25, 0.15,
         0.30, 0.20, 0.15, 0.05, 7.40]


def build_entry():
    text = "\n".join(LINES)
    assert abs(sum(GRAMS) - 10.00) < 1e-9
    assert 1 <= len(text) <= 800
    return text


def main():
    text = build_entry()
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
