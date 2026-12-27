"""Rank scored candidates without changing the caller's order."""


def top_hits(rows, *, limit=2, minimum=0.5):
    if limit < 0:
        raise ValueError("limit must be nonnegative")
    kept = [(name, score) for name, score in rows if score >= minimum]
    return sorted(kept, key=lambda pair: pair[1], reverse=True)[:limit]


if __name__ == "__main__":
    candidates = [("A", 0.5), ("B", 0.9), ("C", 0.9), ("D", 0.1)]
    print(top_hits(candidates))
    print(top_hits(candidates, limit=3))
    print("input:", candidates)
