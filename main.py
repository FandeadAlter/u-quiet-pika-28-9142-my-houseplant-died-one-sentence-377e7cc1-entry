#!/usr/bin/env python3
"""Drowned Like a Victorian Stowaway.

Writes one deterministic sentence — a houseplant's excuse for dying
while its owner was away — to entry.txt in the output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "You panicked before your Uber, dumped half a pitcher on my roots, "
    "and closed the curtains, so I drowned in the dark like a Victorian stowaway."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
