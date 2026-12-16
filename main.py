#!/usr/bin/env python3
"""Write the inspired-by Mahogany Teakwood kitchen candle recipe.

Original blend built only from the public notes (rich mahogany, black
teakwood, dark oak, frosted lavender). Mass check: 180 g coconut-soy wax
+ 16 g fragrance (6 + 5 + 3 + 2) = 196 g total; fragrance load is
16 / 180 = 8.9% of the wax weight, inside the usual 8-10% band for
coconut-soy container wax.
"""

import os
import sys

ENTRY = """Mahogany Teakwood, inspired-by kitchen candle (my own blend from the public notes, not the proprietary formula)
Makes one 240 ml amber jar, about 7.5 cm across.
Weigh: 180 g coconut-soy wax; 16 g fragrance (8.9% of the wax weight): 6 g rich mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender oils; one CD 12 cotton wick.
1. Stick the wick centred in the jar; warm the jar in a low oven so the wax grips the glass.
2. Melt the wax in a jug in a water bath to 80°C (176°F), never over direct heat.
3. Off the heat, cool to 65°C (149°F), add all 16 g fragrance, stir gently 2 minutes so it binds, not pools.
4. Pour slowly at 60°C (140°F) down the wick, tap out bubbles, centre the wick with a peg; leave undisturbed 24 hours.
Cure 7 days before first burn (14 for full throw); the woods deepen, the lavender softens into them.
Safety: trim the wick to 5 mm before every burn, burn at most 4 hours, never leave it unattended, stop with 1 cm of wax left."""


def validate(text: str) -> str | None:
    """Return an error message if *text* is not a valid entry, else None."""
    if not 1 <= len(text) <= 1000:
        return f"entry length {len(text)} outside 1-1000"
    if not text.strip():
        return "entry is only whitespace"
    return None


def main() -> int:
    text = ENTRY
    error = validate(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
