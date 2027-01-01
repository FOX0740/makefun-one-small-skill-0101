#!/usr/bin/env python3
"""Write a short receipt for one small, useful coding-CLI skill."""

import os
from pathlib import Path

ENTRY = """RECEIPT
Name: ripgrep -F (exact-string search)
Sentence: Type one phrase and it shows every file and line where that exact text lives, so you stop guessing, open the right place first, and fix the bug without hunting.
Score: 94/100
Number: 1"""


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)

    written = output_path.read_text(encoding="utf-8")
    assert 1 <= len(ENTRY) <= 280, f"entry length out of range: {len(ENTRY)}"
    assert written.strip() == ENTRY
    assert written == ENTRY + "\n"
    # Extra read-back verification: required receipt markers, no
    # leading/trailing whitespace on any line, and expected file mode.
    for marker in ("RECEIPT", "Name:", "Sentence:", "Score: 94/100", "Number: 1"):
        assert marker in ENTRY, f"missing marker: {marker}"
    assert ENTRY == ENTRY.strip(), "entry has surrounding whitespace"
    assert all(line == line.strip() for line in ENTRY.splitlines()), (
        "a line has leading/trailing whitespace"
    )
    assert (output_path.stat().st_mode & 0o777) == 0o644, "unexpected file mode"
    print(f"Wrote {output_path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
