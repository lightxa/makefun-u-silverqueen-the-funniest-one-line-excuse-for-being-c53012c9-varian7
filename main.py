"""One line excuse entry, assembled from a setup and a payoff clause."""

from pathlib import Path


def build_entry() -> str:
    setup = "Sorry I'm late: Mum called for a quick chat"
    payoff = "now I'm fully updated on a neighbour I've never met."
    joiner = ", and "
    entry = joiner.join((setup, payoff))
    validate(entry)
    return entry


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.startswith("Sorry I'm late:"):
        raise ValueError("entry must open with the apology")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    if not 1 <= len(entry) <= 280:
        raise ValueError("entry length out of range")


def emit(entry: str) -> None:
    targets = (Path("/output/entry.txt"), Path("entry.txt"))
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(entry + "\n", encoding="utf-8")
            return
        except OSError:
            continue
    print(entry)


def main() -> None:
    emit(build_entry())


if __name__ == "__main__":
    main()
