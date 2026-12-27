#!/usr/bin/env python3
"""Died on Principle — one-sentence entry.

Writes the exact entry text to ``entry.txt`` inside ``OUTPUT_DIR``
(default ``/output``), with no trailing newline. Deterministic:
no randomness, no network, no timestamps.
"""

import os
import sys
import tempfile
from pathlib import Path

ENTRY = "With respect, you left me facing a radiator with a sticky note that said 'be strong,' so I made the only dignified choice a fern has left and died on principle."
MAX_CHARS = 240


def validate(text: str) -> str | None:
    """Return an error message if the entry is invalid, else None."""
    if not text or text != text.strip():
        return "entry must be non-empty with no surrounding whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} chars, max is {MAX_CHARS}"
    if text[-1] not in ".!?":
        return "entry must end with terminal punctuation"
    return None


def main() -> int:
    error = validate(ENTRY)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    if output_dir.exists() and not output_dir.is_dir():
        print(
            f"error: OUTPUT_DIR {output_dir} exists and is not a directory",
            file=sys.stderr,
        )
        return 1
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"

    # Atomic write: write to a temp file in the same directory, then
    # rename over the target, so entry.txt is never left truncated.
    fd, tmp_name = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as tmp:
            tmp.write(ENTRY)
        # mkstemp creates the temp file mode 0600 and os.replace
        # preserves it, which can leave entry.txt unreadable to the
        # grader; make it world-readable before the atomic rename.
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise

    print(f"wrote {target} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
