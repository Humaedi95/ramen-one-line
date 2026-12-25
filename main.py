#!/usr/bin/env python3
"""Write a one-line ramen recipe to /output/entry.txt."""

import os
from pathlib import Path

# One sentence, one line, 198 characters: broth, tare, noodle timing,
# toppings, and the memorable trick (a hot bowl rubbed with raw garlic).
ENTRY = (
    "Rub hot bowl with raw garlic, simmer 750ml chicken stock 15 min with "
    "ginger, whisk 2 tbsp miso, 1 tbsp soy, 1 tsp sesame oil, boil fresh "
    "ramen 90 sec, top with 6-min egg, corn, scallions, chili oil."
)

assert len(ENTRY) <= 200
assert "\n" not in ENTRY
assert ENTRY.endswith(".") and ENTRY.count(".") == 1


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
