"""Exhibit A — one-line entry for the make.fun bounty
"One Line: The Fridge at Midnight".

Writes the entry sentence to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output), then reads it back and checks the gate:
UTF-8 text, 1-280 characters, a single sentence.
"""

import os
from pathlib import Path

ENTRY = (
    "I opened the fridge at midnight to find the last slice of cake "
    "labelled 'EXHIBIT A' in my sister's handwriting, with tomorrow's "
    "date and a witness line for the milk."
)

MIN_CHARS = 1
MAX_CHARS = 280


def output_dir() -> Path:
    """Return the directory the grader expects entry.txt in."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")

    written = target.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the entry text"
    assert MIN_CHARS <= len(written) <= MAX_CHARS, (
        f"entry is {len(written)} characters, gate is "
        f"{MIN_CHARS}-{MAX_CHARS}"
    )
    # The gate is one sentence on one line: no line breaks, and the
    # only sentence terminator is the final full stop.
    assert "\n" not in written and "\r" not in written, (
        "entry must be a single line"
    )
    assert written.endswith(".") and written.count(".") == 1, (
        "entry must be exactly one sentence ending in a full stop"
    )
    print(f"Wrote {len(written)} characters to {target}")


if __name__ == "__main__":
    main()
