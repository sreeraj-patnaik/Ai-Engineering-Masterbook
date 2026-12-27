# Chapter 03 · Answers

## Practice

```python
from gaibook.foundations.notices import MemoryReader, Notice, contains, first

reader = MemoryReader(("A|Fee deadline", "bad"))
assert first(reader, contains("fee")) == Notice("A", "Fee deadline")
try:
    with reader.open() as rows:
        list(rows)
except ValueError as error:
    assert "line 2" in str(error)
else:
    raise AssertionError("expected the malformed second line")

def both(a, b):
    if not a.strip() or not b.strip():
        raise ValueError("two nonblank terms required")
    left, right = contains(a), contains(b)
    return lambda row: left(row) and right(row)

assert first(reader, both("fee", "deadline")).code == "A"
```

The first match short-circuits iteration. The full scan validates more data and exposes the malformed row. The two-term filter rejects empty inputs explicitly. Otherwise an empty substring would match every string.

## Assessment

1. Execution starts at the first request for a value, for example next or a for loop.
2. The context manager that opened the stream closes it on exit, including exceptional exit.
3. An unvisited suffix can still be corrupt. Use a full validation pass at ingestion time when integrity of the whole source matters. The parameterized test_real_handle_closes in tests/unit/test_notices.py checks the actual handle.

## Synthetic notices · v1

Authored for Chapter 03. All three records are fictional and dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). No student records or real deadlines. UTF-8, one ID and one message per nonblank line, separated at the first vertical bar. The Telugu word ఫీజు means fee. This is a parsing fixture, unsuitable for model training or quality claims.
