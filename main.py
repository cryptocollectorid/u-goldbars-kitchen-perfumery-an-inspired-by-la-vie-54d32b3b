#!/usr/bin/env python3
"""Write a short inspired-by perfume recipe to entry.txt.

Original blend from La Vie Est Belle's public notes only; not the
proprietary formula. Python 3 standard library only, deterministic.
"""

import os
from pathlib import Path

ENTRY = """Sweet Iris, inspired by La Vie Est Belle (30.00 g)
Original public-notes blend, not the proprietary formula. Cosmetic-grade; 0.01 g scale.
Top: blackcurrant bud absolute 0.20 g, pear accord 0.40 g.
Heart: orris (iris) butter 10% 0.50 g, jasmine absolute 0.40 g, orange blossom absolute 0.30 g.
Base: praline accord 0.50 g, vanilla absolute 0.40 g, patchouli oil 0.20 g, tonka bean absolute 0.10 g.
Perfumer's alcohol 27.00 g (concentrates 3.00 g; total 30.00 g).
1. Tare clean glass bottle; add base, heart, top, swirling each time.
2. Add alcohol, cap, shake 30 seconds.
3. Macerate dark/cool 3 weeks; shake daily week 1, then rest.
4. Optional: chill overnight, coffee-filter to spray bottle, rest 2 days.
Patch test inside elbow 24 hours; do not wear if irritation occurs."""


def validate(text: str) -> str:
    """Enforce the 1-800 character, non-blank entry gate."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = validate(ENTRY + "\n")
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
