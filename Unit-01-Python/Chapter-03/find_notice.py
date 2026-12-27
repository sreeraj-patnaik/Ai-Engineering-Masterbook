"""Chapter 03. Run from the repository root with Python 3.12.

    python Unit-01-Python/Chapter-03/find_notice.py

Implementation: src/gaibook/foundations/notices.py
"""
from pathlib import Path

from gaibook.foundations.notices import FileReader, contains, counted, first

DATA = Path(__file__).with_name("notices.txt")


def main() -> None:
    hits: list[str] = []
    reader = FileReader(DATA)
    match = counted(contains("deadline"), hits)
    result = first(reader, match)
    if result is None:
        print("No matching notice")
        return
    print(result.code, result.text)
    print("Matches visited:", hits)


if __name__ == "__main__":
    main()
