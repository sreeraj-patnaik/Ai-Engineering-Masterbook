"""Describe the *running* interpreter without enumerating the environment."""
import argparse
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path


def distribution_version(name: str) -> str:
    try:
        return version(name)
    except PackageNotFoundError:
        return "absent"


def describe() -> dict[str, str]:
    return {
        "executable": sys.executable,
        "python": sys.version.split()[0],
        "prefix": sys.prefix,
        "virtual": str(sys.prefix != sys.base_prefix),
        "pip": distribution_version("pip"),
        "gaibook": distribution_version("gaibook"),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expect", type=Path, help="expected environment directory")
    expected = parser.parse_args().expect
    for key, value in describe().items():
        print(f"{key} = {value}")
    if expected is not None and Path(sys.prefix).resolve() != expected.resolve():
        print("Wrong environment. Run the Python executable inside the expected directory.",
              file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
