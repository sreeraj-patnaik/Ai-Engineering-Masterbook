"""Convert a complete, validated batch before replacing a previous export."""
import argparse
import csv
import json
import logging
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

from .notices import FileReader

LOG = logging.getLogger(__name__)


def convert(source: Path, destination: Path, *, campus: str) -> int:
    """Export small batches. Invalid input must leave the last good file intact."""
    if not campus.strip():
        raise ValueError("provide --campus or set CAMPUS_NAME")
    if source.resolve() == destination.resolve():
        raise ValueError("source and output must differ")
    suffix = destination.suffix.lower()
    if suffix not in {".csv", ".json"}:
        raise ValueError("output must end in .csv or .json")
    rows = []
    seen = set()
    with FileReader(source).open() as records:
        for record in records:
            if record.code in seen:
                raise ValueError(f"duplicate ID at record {len(rows) + 1}")
            seen.add(record.code)
            rows.append({"campus": campus.strip(), "id": record.code, "text": record.text})

    temp = None
    try:
        with NamedTemporaryFile(mode="w", dir=destination.parent, encoding="utf-8",
                                newline="", delete=False) as stream:
            temp = Path(stream.name)
            if suffix == ".csv":
                writer = csv.DictWriter(stream, fieldnames=["campus", "id", "text"])
                writer.writeheader()
                writer.writerows(rows)
            else:
                json.dump(rows, stream, ensure_ascii=False, indent=2)
                stream.write("\n")
        temp.replace(destination)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)
    return len(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--campus", default=os.getenv("CAMPUS_NAME", ""))
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    try:
        count = convert(args.source, args.output, campus=args.campus)
    except (OSError, ValueError) as exc:
        LOG.error("%s: %s", type(exc).__name__, exc)
        return 2
    LOG.info("wrote %d notices", count)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
