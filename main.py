# SPDX-License-Identifier: MIT
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes a single sales-pitch line (at most 199 characters) to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os

LINE = (
    # 164 characters: a resale/monopoly pitch — funny, gives the penguin a
    # profit motive, and sidesteps the snow, cold and fish jokes.
    "Buy this ice, flip it to the seals for triple, and retire to your own "
    "private floe by lunch — I'm practically handing you a monopoly in a "
    "bag, yours for one pebble."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
