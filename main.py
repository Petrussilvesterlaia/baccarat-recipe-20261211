#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home-recipe entry text.

The program is self-contained: the recipe lives in ENTRY below and is
written verbatim to /output/entry.txt, the path the make.fun gate reads.
"""

import sys
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 1000

ENTRY = """Rouge at Home (an original blend from BR540's public notes)
Perfumery suppliers sell all by name: Safraleine (saffron), jasmine absolute, Hedione, Iso E Super, ambroxan, ethyl maltol (sugar-cane sweet), fir balsam, Atlas cedar, low-atranol oakmoss, DPG, 96% perfumer's alcohol.
Concentrate (10.00 g): Safraleine 0.30, jasmine 0.50, Hedione 1.60, Iso E Super 2.80, ambroxan 1.80, ethyl maltol 0.40, fir balsam 0.60, cedarwood 0.70, oakmoss 0.05, DPG 1.25.
Warm DPG in a bain-marie; dissolve ethyl maltol + ambroxan. Off heat add fir balsam, oakmoss, cedarwood, then Iso E Super + Hedione, jasmine last, Safraleine very last for a bright top. Cap, rest 48 h.
Mix 10 g into 40 g alcohol: 50 g at 20% parfum, 60 ml atomiser. Macerate 3-4 weeks cool/dark, shake daily week 1. Ready when alcohol bite fades, saffron smooths, crystals gone; chill/filter haze.
Wear 2 sprays on pulse points; store upright, cool, dark. Patch-test, avoid broken skin, heed SDS/IFRA limits: oakmoss stays a trace. Flammable."""


def validate(text: str) -> str | None:
    """Return an error message if the text would fail the gate, else None."""
    if not text.strip():
        return "entry text is empty or only whitespace"
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return f"entry text is {len(text)} characters, gate allows 1-1000"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"entry text is not encodable as UTF-8: {exc}"
    return None


def main() -> int:
    problem = validate(ENTRY)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
