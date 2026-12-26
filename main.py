#!/usr/bin/env python3
"""Drowned Like a Victorian Stowaway.

Writes one deterministic sentence — a houseplant's excuse for dying
while its owner was away — to ``entry.txt`` in the output directory.

Contract:
    * The entry text is fixed: no randomness, clock, network, or input,
      so every run produces byte-identical output.
    * The entry is a single sentence of at most 200 characters.
    * The output directory comes from the ``OUTPUT_DIR`` environment
      variable and defaults to ``/output`` when it is unset.
    * ``entry.txt`` contains exactly the entry text in UTF-8, with no
      trailing newline.
"""

import os
from pathlib import Path

MAX_ENTRY_CHARS = 200
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"

ENTRY = (
    "You panicked before your Uber, dumped half a pitcher on my roots, "
    "and closed the curtains, so I drowned in the dark like a Victorian stowaway."
)


def validate_entry(entry: str) -> None:
    """Raise ValueError unless *entry* is one sentence within the limit.

    Checked explicitly (rather than with ``assert``) so validation still
    runs under ``python3 -O``.
    """
    if not 1 <= len(entry) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_ENTRY_CHARS} characters, got {len(entry)}"
        )
    if entry != entry.strip() or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    if not entry.endswith(".") or entry.count(".") != 1:
        raise ValueError("entry must be a single sentence ending in one period")


def main() -> None:
    """Validate the fixed entry, then write it verbatim (no newline)."""
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    output_dir.mkdir(parents=True, exist_ok=True)
    # write_text adds nothing of its own, so the file ends at the period.
    (output_dir / OUTPUT_FILENAME).write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
