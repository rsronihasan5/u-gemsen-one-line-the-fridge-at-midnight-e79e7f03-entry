#!/usr/bin/env python3
"""Write the one-line entry for the Fridge at Midnight bounty.

The line is 269 characters: one sentence, inside the 1-280 gate.
"""

import os
from pathlib import Path

LINE = (
    "At midnight I opened the fridge for a glass of water and somehow "
    "assembled a tasting menu—one pickle, a spoonful of jam straight "
    "from the jar, a pinch of shredded cheese, and three cold "
    "noodles—eaten over the sink like a raccoon with a mortgage and "
    "a fear of witnesses."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
