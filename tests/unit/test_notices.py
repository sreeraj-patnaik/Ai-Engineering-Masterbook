from pathlib import Path

import pytest

from gaibook.foundations.notices import (
    FileReader, MemoryReader, Notice, contains, counted, first, parse,
)


@pytest.mark.parametrize("raw, wanted", [
    ("", []), (" \n\n", []),
    (" N01 |ఫీజు | fee\r\n\n", [Notice("N01", "ఫీజు | fee")]),
])
def test_reader_contract(tmp_path, raw, wanted):
    path = tmp_path / "mixed sample.txt"
    path.write_bytes(raw.encode("utf-8"))
    for reader in (FileReader(path), MemoryReader(tuple(raw.splitlines(True)))):
        with reader.open() as rows:
            assert list(rows) == wanted
        assert first(reader, contains("absent")) is None


@pytest.mark.parametrize("bad", ["|secret", "id| ", "no delimiter"])
def test_invalid_rows(bad):
    with pytest.raises(ValueError, match="^Invalid notice at line 3$"):
        list(parse(["a|ok", "", bad]))


def test_lazy():
    def guarded():
        yield "a|first"
        raise AssertionError("read too far")

    assert next(parse(guarded())) == Notice("a", "first")


def test_closures_and_decorator():
    a, b = contains("Tuition"), contains("hostel")
    log = []
    wrapped = counted(a, log)
    assert wrapped.__name__ == a.__name__ and wrapped.__wrapped__ is a
    item = Notice("A", "TUITION")
    assert wrapped(item) and not b(item)
    assert not wrapped(Notice("B", "hostel"))
    assert log == ["A"]


@pytest.mark.parametrize("mode", ["finish", "stop", "error"])
def test_real_handle_closes(monkeypatch, tmp_path, mode):
    path = tmp_path / "sample.txt"
    path.write_text("a|yes\n" + ("bad" if mode == "error" else "b|no"),
                    encoding="utf-8")
    handles = []
    original = Path.open

    def track(*args, **kwargs):
        handle = original(*args, **kwargs)
        handles.append(handle)
        return handle

    monkeypatch.setattr(Path, "open", track)
    reader = FileReader(path)
    if mode == "stop":
        assert first(reader, contains("yes")) == Notice("a", "yes")
    elif mode == "error":
        with pytest.raises(ValueError, match="line 2"):
            with reader.open() as rows:
                list(rows)
    else:
        with reader.open() as rows:
            assert len(list(rows)) == 2
    assert len(handles) == 1 and handles[0].closed
    with path.open(encoding="utf-8") as stream:
        assert stream.readline() == "a|yes\n"
