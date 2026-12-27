"""Intentionally exit with a traceback, without modifying a file."""
from pathlib import Path

from gaibook.foundations.notices import FileReader


def load(path: Path):
    try:
        with FileReader(path).open() as records:
            return list(records)
    except ValueError as exc:
        raise RuntimeError(f"Cannot import {path.name}") from exc


if __name__ == "__main__":
    print(load(Path(__file__).with_name("broken.txt")))
