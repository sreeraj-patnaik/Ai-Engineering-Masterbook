import csv
import json
from pathlib import Path
from unittest.mock import patch

import pytest

from gaibook.foundations.export import convert


@pytest.fixture
def source(tmp_path):
    path = tmp_path / "campus notes.txt"
    path.write_text('N01|ఫీజు, "Friday" | noon\n', encoding="utf-8")
    return path


@pytest.mark.parametrize("kind", ["csv", "json"])
def test_round_trip(source, tmp_path, kind):
    target = tmp_path / ("result." + kind)
    assert convert(source, target, campus="East") == 1
    with target.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream)) if kind == "csv" else json.load(stream)
    assert rows == [{"campus": "East", "id": "N01", "text": 'ఫీజు, "Friday" | noon'}]


@pytest.mark.parametrize("tail,reason", [
    ("bad", "line 2"), ("N01|Again", "duplicate ID")
])
def test_bad_batch_keeps_last_good_output(source, tmp_path, tail, reason):
    target = tmp_path / "out.json"
    target.write_bytes(b"[]")
    with source.open("a", encoding="utf-8") as handle:
        handle.write(tail)
    with pytest.raises(ValueError, match=reason):
        convert(source, target, campus="East")
    assert target.read_bytes() == b"[]"


def test_failed_replace(source, tmp_path):
    target = tmp_path / "out.json"
    target.write_bytes(b"[]")
    with patch.object(Path, "replace", side_effect=PermissionError("busy")):
        with pytest.raises(PermissionError):
            convert(source, target, campus="East")
    assert target.read_bytes() == b"[]"
    assert set(tmp_path.iterdir()) == {source, target}


def test_bad_options(source, tmp_path):
    with pytest.raises(ValueError, match="must differ"):
        convert(source, source, campus="East")
    with pytest.raises(ValueError, match="must end"):
        convert(source, tmp_path / "out.ini", campus="East")
    with pytest.raises(ValueError, match="campus"):
        convert(source, tmp_path / "out.csv", campus=" ")
