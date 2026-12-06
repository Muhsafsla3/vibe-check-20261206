"""Write the vibe-check entry to /output/entry.txt."""

from pathlib import Path


def entry_text() -> str:
    return (
        "helpers.py is 4,000 lines, imports itself through a friend, "
        "and every bug fix starts by apologising to a function named do_stuff2."
    )


def output_path() -> Path:
    return Path("/output/entry.txt")


def write_entry() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry_text(), encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
