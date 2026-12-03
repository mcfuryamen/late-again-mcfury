"""Late Again: Funniest One-Line Excuse — entry v2.

Writes a single self-contained, deadpan one-line excuse to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Standard library only. Fully deterministic: no randomness, no clock,
no network, no input. The same line is produced on every run.
(The line is a fixed constant, so output cannot vary between runs.)
"""

import os

LINE = (
    "My smart lock updated itself overnight and forgot who I was, "
    "so I spent forty minutes locked out of my own flat arguing "
    "with the front door."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
