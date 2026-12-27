"""Default mode is extractive. --live calls the local model with scoped text."""
import argparse
from contextlib import closing
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory

from gaibook.campus import Principal, answer, build, ollama

parser = argparse.ArgumentParser()
parser.add_argument("--live", action="store_true")
args = parser.parse_args()
with TemporaryDirectory() as directory:
    path = Path(directory) / "lab.db"
    with closing(sqlite3.connect(path)) as writer:
        build(writer, Path(__file__).with_name("notices.json"))
    with closing(sqlite3.connect(path)) as db:
        user = Principal("East", "student")
        for query in ["fee deadline", "payroll deadline", "exam deadline", "deadline"]:
            print(query, "->", answer(db, user, query, ollama if args.live else None))
