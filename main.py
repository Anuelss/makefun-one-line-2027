"""One Line, 2027 — make.fun entry (program/v1).

Writes a single sharp, bold sentence predicting Bitcoin in 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Pure Python standard library only. Deterministic: the same bytes on
every run. No network, no secrets, no files read from outside the repo.
"""

import os

ENTRY_LINE = (
    "Bitcoin hits $250,000 in 2027 \u2014 and the bears who called it "
    "a bubble will be the ones quietly buying the top."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")
    # Read-back verification: the file must hold exactly the entry line.
    with open(entry_path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    assert written == ENTRY_LINE + "\n", "entry.txt does not match ENTRY_LINE"
    assert 1 <= len(ENTRY_LINE) <= 200, "entry line must be 1-200 characters"
    assert ENTRY_LINE.strip() == ENTRY_LINE, "entry line must not be only whitespace"


if __name__ == "__main__":
    main()
