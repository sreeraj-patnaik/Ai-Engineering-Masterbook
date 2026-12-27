"""Keep the process-pool worker importable even under python -m cProfile."""


def compute(i: int) -> int:
    return sum((n + i) % 97 for n in range(150_000))
