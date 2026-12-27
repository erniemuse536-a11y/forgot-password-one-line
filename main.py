"""Forgot Your Password Again: The One-Line Excuse (make.fun entry).

Emits a single original excuse for forgetting a password, storing it
in /output/entry.txt for the sealed scorer and printing it as well.
Only the standard library is used; the run is offline and repeatable.
"""

import os
from pathlib import Path

EXCUSE = (
    "I set it to something unforgettable at 2am, and apparently "
    "2am me has since entered witness protection."
)


def validate(text: str) -> str:
    """Check the entry against the gate before anything is written.

    The gate asks for UTF-8 text of 1-160 characters on a single
    line, forming one sentence, free of links, handles, and any
    personal details.
    """
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry has {len(text)} characters, gate is 1-160")
    if not text.strip():
        raise ValueError("entry must contain more than whitespace")
    text.encode("utf-8")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on one line")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    lowered = text.lower()
    for marker in ("http", "www.", "@", "#"):
        if marker in lowered:
            raise ValueError(f"entry must not contain {marker!r}")
    return text


def main() -> None:
    validate(EXCUSE)
    os.umask(0o022)
    try:
        destination = Path("/output")
        destination.mkdir(parents=True, exist_ok=True)
        target = destination / "entry.txt"
        target.write_text(EXCUSE + "\n", encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        # Running locally without /output access: stdout still shows it.
        pass
    print(EXCUSE)


if __name__ == "__main__":
    main()
