#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "A Thank-You Letter a Teacher Would Keep"
($2.05, 3 paid places (1st $1.05 / 2nd $0.60 / 3rd $0.40), $0.40 entry fee, https://make.fun/bounty/u-anhtan7d123-a-thank-you-letter-a-teacher-would-keep-be81066a),
by @piratedyan-02.

The text is fixed and deterministic: the program writes the same bytes
on every run. Gate: 1 to 400 characters; this entry is 329 characters.
"""

import os
from pathlib import Path

LINE = 'Dear Bu Ratna, thank you for lending me your own copy of Laskar Pelangi when the library had none left, and for the note tucked inside: ‘read slowly, dream loudly.’ I still have that note taped above my desk, and on hard days it still works. Thank you for believing a quiet kid from the back row had a story worth telling. — Andi'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
