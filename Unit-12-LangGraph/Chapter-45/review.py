"""An in-memory research workflow with replayable approval. No publication."""
from pathlib import Path
import sqlite3
from contextlib import closing
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command, interrupt
from gaibook.campus import Principal, answer, build

SOURCE = Path(__file__).resolve().parents[2] / "Unit-09-RAG/Chapter-36/notices.json"


class State(TypedDict, total=False):
    question: str
    query: str
    attempts: int
    draft: str
    status: str


def plan(state):
    return {"query": state["question"], "attempts": 0}


def search(state):
    with closing(sqlite3.connect(":memory:")) as db:
        build(db, SOURCE)
        result = answer(db, Principal("East", "student"), state["query"])
    return {"draft": result, "attempts": state["attempts"] + 1}


def assess(state):
    if state["draft"] != "Insufficient evidence":
        return "review"
    if state["attempts"] < 2 and state["query"] == "tuition deadline":
        return "revise"
    return "abstain"


def review(state):
    accepted = interrupt({"draft": state["draft"]})
    return {"status": "approved locally" if accepted is True else "rejected"}


flow = StateGraph(State)
flow.add_node("plan", plan)
flow.add_node("search", search)
flow.add_node("revise", lambda s: {"query": "fee deadline"})
flow.add_node("review", review)
flow.add_node("abstain", lambda s: {"status": "no evidence"})
flow.add_edge(START, "plan")
flow.add_edge("plan", "search")
flow.add_conditional_edges("search", assess, ["review", "revise", "abstain"])
flow.add_edge("revise", "search")
flow.add_edge("abstain", END)
flow.add_edge("review", END)
graph = flow.compile(checkpointer=InMemorySaver())

if __name__ == "__main__":
    for i, (q, approve) in enumerate([("tuition deadline", False),
                                      ("project deadline", True), ("exam deadline", True)]):
        config = {"configurable": {"thread_id": str(i)}}
        state = graph.invoke({"question": q}, config)
        if state.get("__interrupt__"):
            print("paused:", state["draft"])
            state = graph.invoke(Command(resume=approve), config)
        print(state["attempts"], state["status"])
        assert state["status"] == ["rejected", "approved locally", "no evidence"][i]
