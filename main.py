#!/usr/bin/env python3
"""Roast the Smart Fridge: One Line, Best Laugh Wins — make.fun.

Writes a single-line roast of the author's smart fridge to
/output/entry.txt. Deterministic: the same entry text on every run.
"""

import os

ENTRY = (
    "My smart fridge knows I opened it at 2 a.m. for cake and still "
    "flashes 'healthy recipes' like a disappointed personal trainer."
)


def main() -> None:
    # Self-check gate: mirror the competition gate (RULES.txt) before writing.
    # Entry must be UTF-8 text of 1 to 160 characters, not only white space,
    # a single line, and must roast a smart fridge / smart home gadget.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1..160"
    assert ENTRY.strip(), "entry is only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY, "entry is not UTF-8"
    assert "fridge" in ENTRY.lower(), "entry must roast the smart fridge"
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check: what was written must be byte-for-byte the entry.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written output differs from ENTRY"
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
