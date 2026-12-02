#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one sharp, funny sentence arguing an unpopular food opinion
to /output/entry.txt (see competition.yaml: gate is 1-180 UTF-8 chars,
single line, single sentence).

Stdlib only.
"""

from pathlib import Path

ENTRY = "If your mashed potatoes need gravy, you didn't make mashed potatoes \u2014 you built a gravy delivery system."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Gate self-check (competition.yaml): UTF-8 text, 1-180 chars,
    # single line, not only white space. Fail loudly, never write invalid.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry length {len(text)} outside 1-180"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must be a single sentence"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
