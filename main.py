"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Writes exactly one English line, in the cat's own unapologetic voice,
to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, else /output).
"""

import os

# The excuse: a denial that escalates into a farewell. The cat admits
# to two taps, then reframes the fatal third touch as politeness --
# it was only waving goodbye to a mug that had already chosen to fall.
LINE = (
    "I only tapped your mug twice; the third time was just me "
    "waving goodbye as it chose the floor over both of us."
)

MAX_CHARS = 280


def validate(line: str) -> str:
    """Return the line unchanged if it passes the competition gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    line.encode("utf-8")  # must be UTF-8 encodable
    return line


def output_path() -> str:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    line = validate(LINE)
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
