#!/usr/bin/env python3
"""gps-no-idea: one joke line, spoken by a GPS to a lost driver.

make.fun bounty: The GPS Has No Idea Where You Are
(u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

The program is deterministic: it writes exactly one fixed line of
dialogue to <MAKEFUN_OUTPUT_DIR>/entry.txt, no trailing newline.
Standard library only, no network, no randomness, no clock.
"""

import os
import stat
from pathlib import Path

# The joke: the GPS announces arrival with total confidence, and the
# destination turns out to be a cornfield. The laugh comes from the
# machine's cheerful certainty colliding with being completely lost.
JOKE = (
    "You have arrived at your destination: a cornfield. "
    "I was very sure about this one."
)


def main() -> None:
    # Gate guard: the entry must be 1-200 characters, not only whitespace.
    assert 1 <= len(JOKE) <= 200 and JOKE.strip(), "joke breaks the gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(JOKE, encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
