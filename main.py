"""Defend Your Weirdest Food Combo in One Line entry.

Writes a single-line defense of vanilla ice cream with soy sauce to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt as a fallback).
Python 3.13 standard library only.
"""

import os

ENTRY = (
    "Lab log, 2019: vanilla ice cream, three drops of soy sauce. "
    "Salt makes cream taste more like cream — "
    "214 scoops in, zero regrets, one convert: my mother."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-199
    # characters, not only whitespace, as a single line.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert "\n" not in text, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Round-trip self-check: what the grader reads must be exactly the
    # entry plus one trailing newline, nothing else.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", (
        f"entry.txt mismatch: wrote {len(written)} chars, "
        f"expected {len(ENTRY) + 1}"
    )
    assert written.strip() == text, "entry.txt content drifted from ENTRY"


if __name__ == "__main__":
    main()
