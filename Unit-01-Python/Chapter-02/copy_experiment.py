"""Chapter 02. Run from the repository root with Python 3.12.

    python Unit-01-Python/Chapter-02/copy_experiment.py

Implementation: src/gaibook/foundations/ownership.py
"""
from copy import deepcopy

from gaibook.foundations.ownership import build_request


def main() -> None:
    original = {"topics": ["fees"]}
    alias = original
    shallow = original.copy()
    deep = deepcopy(original)
    request = build_request(original)
    original["topics"].append("late")
    for name, data in [("alias", alias), ("shallow", shallow),
                       ("deep", deep), ("request", request)]:
        print(name, data is original, data["topics"] is original["topics"],
              data["topics"])
    assert request == deep
    assert request["topics"] is not original["topics"]


if __name__ == "__main__":
    main()
