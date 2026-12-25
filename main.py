"""Print one funny sentence reviewing my own life in 2026.

Entry for the make.fun bounty: Funniest One-Line Review of Your
Own Life in 2026. Standard library only, no network, no input.
"""

import os
import sys

# The review itself, kept in small named parts so the turn is easy
# to read: a star rating, one helpful act, then the year it bought.
STARS = "★★☆☆☆"
SETUP = "I unjammed the office printer once in February"
TURN = "then spent the rest of 2026 taking 83 calls"
PUNCHLINE = "as its emergency contact."


def build_entry() -> str:
    """Assemble the one-sentence review from its parts."""
    return f"{STARS}: {SETUP}, {TURN} {PUNCHLINE}"


def output_dir() -> str:
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(entry: str) -> str:
    """Write entry.txt byte-identical to the printed entry."""
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return path


def check_entry(entry: str) -> None:
    """Gate sanity: 1-200 characters, not only whitespace."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if len(entry) > 200:
        raise ValueError("entry is over 200 characters")


def main() -> int:
    entry = build_entry()
    check_entry(entry)
    write_entry(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
