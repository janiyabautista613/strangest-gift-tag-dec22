# SPDX-License-Identifier: MIT
"""The Strangest Gift Tag Under the Christmas Tree — make.fun one-line entry.

Writes exactly one fictional Christmas gift tag (<= 120 characters)
to /output/entry.txt, as the competition gate requires.
"""

from pathlib import Path

# The tag solves a household mystery: every kitchen's missing
# containers did not vanish — they ran off with their lids, and the
# Christmas leftovers are the baby on the way.
LINE = (
    "To: Mom. From: the missing Tupperware: we eloped with the lids. "
    "Don't search \u2014 we're expecting leftovers."
)

MAX_CHARS = 120
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows {MAX_CHARS}")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def main() -> None:
    text = validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(text)
    print(f"({len(text)}/{MAX_CHARS} characters)")


if __name__ == "__main__":
    main()
