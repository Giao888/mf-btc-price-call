"""Entry for make.fun's "Bitcoin Price Call: One Number, One Case".

One definite BTC/USD call for 21:00 WIB (14:00 UTC) on 5 December 2026,
plus the case behind the number. Written to entry.txt and nothing else.
"""

import os

TEXT = "Bitcoin trades at $54,150 at 21:00 WIB on 5 December. After the quantum-panic capitulation to $50,730, price reclaimed the $52,884 realized-price floor with RSI under 20; a relief bounce toward $55,500 resistance is the base case. Wrong if $50,730 breaks again."


def main():
    line = TEXT.strip()
    assert 1 <= len(line) <= 280, "entry must be 1-280 characters"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
