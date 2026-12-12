#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes exactly one line (<=160 chars) to /output/entry.txt: a
three-ingredient recipe naming the ingredients, the exact amounts,
and the one trick (low heat, pull while glossy) that makes cheap
eggs taste like a hotel breakfast. No trailing newline: the gate
counts every character.
"""

import os

LINE = (
    "Whisk 3 eggs with 1 tbsp white miso; scramble low in 1 tbsp "
    "foaming butter, pull while glossy \u2014 silky umami curds like "
    "a $28 hotel breakfast."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be exactly one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
