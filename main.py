"""The Pillow's Alibi: write one funny line to the output directory.

Stdlib only. The stored line lives in entry.txt beside this file;
main.py copies it verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output when the variable is unset).
"""

import os
import shutil
from pathlib import Path

# The pillow pleads its case: it tried to end the nap by going flat,
# and the owner answered by flipping to the cool side -- turning the
# accused pillow into an accomplice. Kept here as a fallback so the
# program still emits the exact line if entry.txt is ever missing.
LINE = (
    "Your Honor, I went flat to wake him, but he flipped me to the "
    "cool side and promoted me from suspect to accomplice."
)


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    if source.is_file():
        shutil.copyfile(source, dest)
    else:
        dest.write_text(LINE, encoding="utf-8")
    # Gate guard: the sealed scorer wants 1..160 UTF-8 characters.
    text = dest.read_text(encoding="utf-8")
    assert 1 <= len(text) <= 160 and text.strip(), "entry.txt outside gate"


if __name__ == "__main__":
    main()
