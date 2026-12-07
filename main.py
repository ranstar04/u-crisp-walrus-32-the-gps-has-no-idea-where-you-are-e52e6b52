"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke — a single line spoken by a GPS unit to a
driver who is completely lost — to ``entry.txt`` in the output
directory the grader provides (``$MAKEFUN_OUTPUT_DIR``, ``/output``
in the sandbox).

Standard library only. No network, no randomness, no arguments:
every run writes the same bytes.
"""

import os
from pathlib import Path

# One spoken GPS line. Canonical arrival phrasing, a destination that
# is plainly wrong (a cornfield, forty miles from anywhere), and the
# machine's cheerful confidence doing all of the comedy. No
# "recalculating" gag: the joke is the confidence itself.
JOKE = (
    "You have arrived. Your destination is a cornfield, "
    "forty miles from anywhere, and I have never been more "
    "confident in my life."
)


def main() -> None:
    text = JOKE
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry is {len(text)} characters, gate is 1-200")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # No trailing newline: the file holds exactly the one line.
    entry_path.write_text(text, encoding="utf-8")
    print(f"wrote {entry_path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
