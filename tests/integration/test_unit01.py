import json
import os
from pathlib import Path
import runpy
import subprocess
import sys

import pytest

UNIT = Path(__file__).resolve().parents[2] / "Unit-01-Python"


def run(script):
    return subprocess.run([sys.executable, "-X", "utf8", str(UNIT / script)],
                          capture_output=True, encoding="utf-8", timeout=30)


@pytest.mark.parametrize("script, expected", [
    ("Chapter-01/first_steps.py", "mean (ms): 40"),
    ("Chapter-02/rank.py", "[('B', 0.9), ('C', 0.9)]"),
    ("Chapter-03/trace_calls.py", "leave average\nrejected: empty sample"),
    ("Chapter-06/port_probe.py", "alternative port:"),
    ("Chapter-06/measure.py", "cpu / processes"),
])
def test_script(script, expected):
    result = run(script)
    assert result.returncode == 0, result.stderr
    assert expected in result.stdout


def test_expected_failure():
    result = run("Chapter-05/diagnose.py")
    assert result.returncode != 0
    assert "Invalid notice at line 3" in result.stderr
    assert "Cannot import broken.txt" in result.stderr


def test_ranking():
    rank = runpy.run_path(str(UNIT / "Chapter-02/rank.py"))["top_hits"]
    rows = [("A", .5), ("B", .9), ("C", .9)]
    assert rank(rows, limit=0) == []
    assert rank(rows, limit=3) == [rows[1], rows[2], rows[0]]
    assert rows[0] == ("A", .5)
    with pytest.raises(ValueError):
        rank(rows, limit=-1)


def test_console_entry_point(tmp_path):
    exe = Path(sys.executable).with_name("notice-export.exe" if os.name == "nt" else "notice-export")
    source = UNIT / "Chapter-04/sample.txt"
    target = tmp_path / "new file.json"
    env = {**os.environ, "PRIVATE_VALUE": "do-not-print-this"}
    env.pop("CAMPUS_NAME", None)
    args = [str(exe), str(source), str(target)]

    def call(*extra):
        result = subprocess.run([*args, *extra], cwd=tmp_path, env=env,
                                capture_output=True, text=True, timeout=15)
        assert env["PRIVATE_VALUE"] not in result.stdout + result.stderr
        return result

    failed = call()
    assert failed.returncode == 2 and "CAMPUS_NAME" in failed.stderr
    assert not target.exists()
    env["CAMPUS_NAME"] = "West"
    assert call().returncode == 0
    assert json.loads(target.read_text(encoding="utf-8"))[0]["campus"] == "West"
    assert call("--campus", "East").returncode == 0
    rows = json.loads(target.read_text(encoding="utf-8"))
    assert rows[1] == {"campus": "East", "id": "N02", "text": "ఫీజు deadline is Friday."}
