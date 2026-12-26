#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

A make.fun entry: one sentence a cook can follow exactly.
Thick shokupan stays pillowy inside while its crust crisps;
grated Gruyere, sharp cheddar and mozzarella melt as one
blend — nutty, sharp, and stretchy. Dijon inside cuts the
richness, mayo-parmesan outside browns deeper than butter,
and a cold cast-iron pan on low gives the cheese time to
melt before the crust can burn.
"""

import os

ENTRY = (
    "Spread Dijon on thick shokupan, pile grated Gruyere, "
    "sharp cheddar and mozzarella; mayo-parmesan the outsides, "
    "cold cast iron low 4 min a side, lid 1 min, "
    "fold the frico skirt in, rest, cut diagonal."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def entry_text() -> str:
    """Return the one-line recipe, exactly as the judge reads it."""
    return ENTRY


def validate(text: str) -> None:
    """Fail loudly if the line would break the gate or the brief.

    The gate wants UTF-8 text of 1 to 200 characters, not only
    white space; the brief wants one line, one sentence, and
    every element named: the bread, the cheese blend, the fat
    on the crust, the low-and-slow heat with its timing, and
    one memorable trick — here the frico skirt folded back in.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line, with no line breaks")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be one sentence ending in a full stop")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    required = {
        "the bread": "thick shokupan",
        "cheese blend": "Gruyere, sharp cheddar and mozzarella",
        "grated, not sliced": "grated",
        "fat on the crust": "mayo-parmesan the outsides",
        "cold pan start": "cold cast iron",
        "low and slow timing": "low 4 min a side",
        "steam-melt lid": "lid 1 min",
        "the trick": "fold the frico skirt in",
        "rest and cut": "rest, cut diagonal",
    }
    missing = [name for name, needle in required.items() if needle not in text]
    if missing:
        raise ValueError("entry is missing: " + ", ".join(missing))


def main() -> None:
    text = entry_text()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Read it back the way the sealed scorer will: raw bytes that
    # must decode as UTF-8 and hold the same single line, still
    # inside the 200-character gate after the round trip.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read().decode("utf-8").rstrip("\n")
    if written != text:
        raise ValueError("written entry does not match the validated line")
    validate(written)
    print(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
