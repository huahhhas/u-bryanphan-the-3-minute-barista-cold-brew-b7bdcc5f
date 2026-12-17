#!/usr/bin/env python3
"""Write one cold brew concentrate recipe to /output/entry.txt.

Gate (from the kit RULES.txt): UTF-8 text of 1 to 180 characters,
not only white space. The recipe must give exact grams of coffee and
water, a grind cue, a steep time, a dilution ratio and one pro secret
that keeps the cup free of bitterness.
"""

import os

ENTRY = (
    "3-min prep: 100g coarse sea-salt coffee+800g cold water (1:8) in jar; "
    "stir 10s, steep 16h at 20C; paper-filter, don't squeeze; "
    "dilute 1:1 water. Secret: 0.5g salt cuts bitterness."
)


def validate(text: str) -> None:
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry length {len(text)} outside gate 1..180")
    if not text.strip():
        raise ValueError("entry is only white space")
    text.encode("utf-8")  # must be valid UTF-8 text
    for required in ("100g", "800g", "coarse", "16h", "1:1", "salt"):
        if required not in text:
            raise ValueError(f"entry missing required element: {required}")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
