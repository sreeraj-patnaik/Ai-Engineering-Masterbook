"""Read ID|text records. The caller owns the context, which owns the file."""
from collections.abc import Callable, Iterable, Iterator
from contextlib import AbstractContextManager, contextmanager
from dataclasses import dataclass
from functools import wraps
from pathlib import Path
from typing import Protocol


@dataclass(frozen=True, slots=True)
class Notice:
    code: str
    text: str


class Reader(Protocol):
    def open(self) -> AbstractContextManager[Iterator[Notice]]: ...


def parse(lines: Iterable[str]) -> Iterator[Notice]:
    for number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        code, sep, text = line.rstrip("\r\n").partition("|")
        if not sep or not code.strip() or not text.strip():
            raise ValueError(f"Invalid notice at line {number}")
        yield Notice(code.strip(), text)


@dataclass
class FileReader:
    path: Path

    @contextmanager
    def open(self) -> Iterator[Iterator[Notice]]:
        with self.path.open(encoding="utf-8") as stream:
            yield parse(stream)


@dataclass
class MemoryReader:
    lines: tuple[str, ...]

    @contextmanager
    def open(self) -> Iterator[Iterator[Notice]]:
        yield parse(self.lines)


type Predicate = Callable[[Notice], bool]


def contains(term: str) -> Predicate:
    needle = term.casefold()

    def matches(record: Notice) -> bool:
        return needle in record.text.casefold()

    return matches


def counted(predicate: Predicate, hits: list[str]) -> Predicate:
    @wraps(predicate)
    def wrapper(record: Notice) -> bool:
        match = predicate(record)
        if match:
            hits.append(record.code)
        return match

    return wrapper


def first(reader: Reader, accept: Predicate) -> Notice | None:
    """Return the first accepted record, or None on exhaustion."""
    with reader.open() as records:
        return next((row for row in records if accept(row)), None)
