"""A small regression set, deliberately too small to estimate general quality."""
from contextlib import closing
from pathlib import Path
import sqlite3

from gaibook.campus import Principal, answer, build, retrieve

source = Path(__file__).resolve().parents[2] / "Unit-09-RAG/Chapter-36/notices.json"
cases = [
    ("fee deadline", "F1"), ("payment deadline", "F1"),
    ("project deadline", "P1"), ("library closes", "L1"),
    ("when do I owe tuition", "F1"),
    ("exam deadline", None), ("payroll deadline", None),
    ("deadline", None), ("fee refund deadline", None),
]
with closing(sqlite3.connect(":memory:")) as db:
    build(db, source)
    user = Principal("East", "student")
    hits = correct = safe = positives = 0
    for q, gold in cases:
        rows = retrieve(db, user, q)
        result = answer(db, user, q)
        if gold is not None:
            positives += 1
            hits += int(bool(rows) and rows[0][1] == gold)
            correct += int(result.endswith(f"[{gold}]"))
        else:
            safe += int(result == "Insufficient evidence")
        print(q, "->", result)
    print("Recall@1", hits, "/", positives)
    print("accepted gold IDs", correct, "/", positives)
    print("correct abstentions", safe, "/", len(cases) - positives)
