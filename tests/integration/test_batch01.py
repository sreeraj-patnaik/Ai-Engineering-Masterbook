import os
from pathlib import Path
import subprocess
import sys

import pytest

from gaibook.foundations.environment import distribution_version
from gaibook.foundations.notices import FileReader, contains, first
from gaibook.foundations.ownership import build_request

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("good", [True, False])
def test_diagnostic_without_launcher(tmp_path, good):
    secret = "SENTINEL-DO-NOT-LOG"
    env = {**os.environ, "PATH": "", "DEMO_KEY": secret}
    env.pop("PYTHONPATH", None)
    run = subprocess.run(
        [sys.executable, "-I", "-m", "gaibook.foundations.environment",
         "--expect", sys.prefix if good else str(tmp_path)],
        cwd=tmp_path, env=env, capture_output=True, text=True, timeout=15,
    )
    assert run.returncode == (0 if good else 2), run.stderr
    assert secret not in run.stdout + run.stderr
    assert ("Wrong environment" in run.stderr) is not good
    for key in ("python", "executable", "virtual", "prefix", "pip", "gaibook"):
        assert key + " = " in run.stdout
    assert "gaibook = 0.2.0" in run.stdout
    assert distribution_version("missing-book-package-for-test") == "absent"


@pytest.mark.parametrize("chapter, fragment", [
    ("01", "gaibook = 0.2.0"),
    ("02", "request False False ['fees']"),
    ("03", "N02 ఫీజు deadline is Friday."),
])
def test_entry_points(tmp_path, chapter, fragment):
    scripts = {
        "01": "Unit-01-Python/Chapter-01/check_python.py",
        "02": "Unit-01-Python/Chapter-02/copy_experiment.py",
        "03": "Unit-01-Python/Chapter-03/find_notice.py"
    }
    script = ROOT / scripts[chapter]
    run = subprocess.run([sys.executable, "-I", "-X", "utf8", str(script)],
                         cwd=tmp_path, capture_output=True, encoding="utf-8",
                         check=True, timeout=15)
    assert fragment in run.stdout


def test_two_reads():
    reader = FileReader(ROOT / "Unit-01-Python/Chapter-03/notices.txt")
    one, two = build_request(), build_request()
    item = first(reader, contains("deadline"))
    assert item is not None
    one["topics"].append(item.code)
    with reader.open() as rows:
        two["topics"].extend(row.code for row in rows)
    assert one["topics"] == ["N02"]
    assert two["topics"] == ["N01", "N02", "N03"]
