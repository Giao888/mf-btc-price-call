"""Bitcoin Price Call: one number, one case — a make.fun entry.

The program writes a single BTC/USD forecast for 21:00 WIB (14:00 UTC)
on 5 December 2026, with the reasoning behind the number, to entry.txt.
"""

from os import environ
from pathlib import Path

CALL = "Bitcoin trades at $54,150 at 21:00 WIB on 5 December. After the quantum-panic capitulation to $50,730, price reclaimed the $52,884 realized-price floor with RSI under 20; a relief bounce toward $55,500 resistance is the base case. Wrong if $50,730 breaks again."

LIMIT = 280


def output_path():
    """Resolve the file the harness grades, from its environment."""
    return Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main():
    # One number, one case: the forecast and its invalidation in one breath.
    forecast = CALL.strip()
    if not 1 <= len(forecast) <= LIMIT:
        raise ValueError("forecast must be 1 to 280 characters")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(forecast, encoding="utf-8")
    print(forecast)


if __name__ == "__main__":
    main()
