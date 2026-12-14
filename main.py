#!/usr/bin/env python3
"""Write one funny note you'd stick on a bathroom mirror.

The note is built like a real one found at 7 a.m.: a compliment
first (gorgeous), then a specific, slightly embarrassing morning
detail only someone who shares the bathroom would notice
(toothpaste on the chin), a small act of care (coffee's on), and
a closing twist that makes the mirror itself the jealous third
party — it gets the reflection, the note-writer gets the kiss.
Warmth carries the wit, so it reads as affection, not a roast.
"""

import os
from pathlib import Path

# One line, under the 140-character gate. The em dash is written as
# an escape so the source stays plain ASCII while the note keeps
# its natural punctuation.
NOTE = (
    "Morning, gorgeous \u2014 toothpaste on your chin, coffee's on; "
    "the mirror's jealous, it gets your reflection, I get the kiss."
)

MAX_CHARS = 140  # sealed gate: /output/entry.txt must be 1-140 characters


def main() -> None:
    char_count = len(NOTE)
    assert 1 <= char_count <= MAX_CHARS, f"char count {char_count} outside 1-{MAX_CHARS}"
    assert "\n" not in NOTE, "note must be a single line"
    assert NOTE.strip(), "note must not be only white space"

    # The grader reads /output; MAKEFUN_OUTPUT_DIR stands in for it locally.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")

    print(NOTE)
    print(f"characters: {char_count}/{MAX_CHARS}")


if __name__ == "__main__":
    main()
