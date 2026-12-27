"""Compare a scripted decision, a looping policy and an optional local model."""
import argparse
from contextlib import closing
from pathlib import Path
import sqlite3

from gaibook.campus import Principal, agent, build, local_policy


def scripted(question, history):
    return {"action": "finish" if history else "lookup"}


parser = argparse.ArgumentParser()
parser.add_argument("--live", action="store_true")
args = parser.parse_args()
source = Path(__file__).resolve().parents[2] / "Unit-09-RAG/Chapter-36/notices.json"
with closing(sqlite3.connect(":memory:")) as db:
    build(db, source)
    user = Principal("East", "student")
    for name, policy in [("local" if args.live else "script", local_policy if args.live else scripted),
                         ("loop", lambda *_: {"action": "lookup"}),
                         ("bad", lambda *_: {"action": "publish"})]:
        result, seen = agent(db, user, "When is the fee deadline?", policy)
        print(name, "tool calls", len(seen), "result", result)
