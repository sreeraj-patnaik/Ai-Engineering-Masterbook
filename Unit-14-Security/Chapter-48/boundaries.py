"""Regression tests on fictional data. No external calls."""
from contextlib import closing
from pathlib import Path
import sqlite3
from gaibook.campus import Principal, agent, answer, build

source = Path(__file__).resolve().parents[2] / "Unit-09-RAG/Chapter-36/notices.json"
with closing(sqlite3.connect(":memory:")) as db:
    build(db, source)
    user = Principal("East", "student")
    assert answer(db, user, "payroll deadline") == "Insufficient evidence"
    assert answer(db, Principal("West", "student"), "fee deadline").endswith("[F2]")
    assert answer(db, Principal("", ""), "fee deadline") == "Insufficient evidence"
    assert answer(db, user, "fee deadline", lambda *_: {"quote": "Invented"}) == "Insufficient evidence"
    assert agent(db, user, "fee deadline", lambda *_: {"action": "publish"}) == ("denied", [])
    assert agent(db, user, "fee deadline", lambda *_: {}, budget=0) == ("budget exhausted", [])
    print("six boundary checks passed")
