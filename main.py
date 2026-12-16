"""The Funniest One-Line Excuse for Being Late, variant 7.

Writes one excuse line to /output/entry.txt. The joke is a familiar
family phone call that was only meant to be quick, ending on the
useless knowledge it left behind. Stdlib only, deterministic,
no network, no input.
"""

import os

LINE = (
    "Sorry I'm late: Mum called for a quick chat, "
    "and now I'm fully updated on a neighbour I've never met."
)

MAX_CHARS = 140


def validate(line: str) -> str:
    """Enforce the gate: UTF-8, non-blank, one line, 1 to 140 chars."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    line.encode("utf-8")
    return line


def write_entry(line: str) -> str:
    """Write to /output/entry.txt, falling back to ./output/entry.txt."""
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(line)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    line = validate(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
