"""Run the same tests from a checkout on Windows and Linux."""
from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    raise SystemExit(subprocess.call([sys.executable, "-m", "pytest", "-q"], cwd=root))
