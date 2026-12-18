"""Deterministic make.fun entry: writes one fixed text to /output/entry.txt.
No dependencies, network, randomness, or secrets. Local fallback only:
./output/entry.txt beside this file when /output is absent.
"""
from pathlib import Path

TEXT = "Libre-inspired kitchen perfume, one 10.00 g bottle (original blend, not the proprietary formula)\nTop: mandarin oil 0.30 g, petitgrain oil 0.15 g, blackcurrant bud absolute 0.05 g, lavender oil 0.20 g\nHeart: lavender oil 0.40 g, orange blossom absolute 0.25 g, jasmine absolute 0.20 g\nBase: vanilla absolute 0.20 g, cedarwood oil 0.15 g, white musk accord 0.05 g, ambergris accord 0.05 g\nPlus: perfumer's alcohol 8.00 g\n1. On a 0.01 g scale, weigh base notes into a glass bottle; swirl.\n2. Add heart notes, then top notes, swirling after each layer.\n3. Add alcohol, cap tightly, shake gently 30 seconds.\n4. Macerate 14 days in a dark cupboard, shaking daily; rest 2 days before wearing.\nPatch test first: dab a little inside your elbow, wait 24 hours, and do not use it if skin reddens or itches."


def main() -> None:
    out = Path("/output")
    if not out.is_dir():
        out = Path(__file__).resolve().parent / "output"
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
