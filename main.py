"""Sell Sunscreen to a Vampire — entry for make.fun bounty
u-azazex-sell-sunscreen-to-a-vampire-77171bae.

Writes a single line (<= 199 characters) that sells sunscreen to a
vampire to /output/entry.txt. The angle is fresh: not the burn, the coffin or the mirror — the
vampire's real loss is daytime life itself. Brunch in daylight is the
thing he cannot have, and one bottle of SPF 50 is what buys it back.
The line opens as a direct sales command ("Buy ...") so the pitch is
unmistakable, then lands the joke in the cape at noon. Short, one breath.
"""

import os

LINE = (
    "Buy SPF 50 and brunch in daylight like everyone else "
    "\u2014 no smoke, no sizzle, no explaining the cape at noon."
)


def main() -> None:
    # Self-check the gate the sealed scorer enforces: 1-199 chars, one line.
    line = LINE.strip()
    assert 1 <= len(line) <= 199, f"line is {len(line)} chars"
    assert "\n" not in line, "line must be a single line"

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
