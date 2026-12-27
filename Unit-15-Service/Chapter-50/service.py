"""Local classroom API. The principal is deliberately fixed, with no login."""
from contextlib import closing
from pathlib import Path
import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel, Field
from gaibook.campus import Principal, answer, build

app = FastAPI()
SOURCE = Path(__file__).resolve().parents[2] / "Unit-09-RAG/Chapter-36/notices.json"


class Question(BaseModel, extra="forbid"):
    text: str = Field(min_length=1, max_length=200)


@app.post("/ask")
def ask(item: Question):
    with closing(sqlite3.connect(":memory:")) as db:
        build(db, SOURCE)
        return {"answer": answer(db, Principal("East", "student"), item.text)}


if __name__ == "__main__":
    from fastapi.testclient import TestClient

    with TestClient(app) as client:
        for body, expected in [({"text": "fee deadline"}, 200),
                               ({"text": "payroll deadline"}, 200),
                               ({"text": "payroll deadline", "role": "staff"}, 422)]:
            response = client.post("/ask", json=body)
            print(response.status_code, response.json().get("answer", "validation failed"))
            assert response.status_code == expected
            if expected == 200:
                assert response.json()["answer"] == ("The fee deadline is Friday. [F1]"
                    if body["text"] == "fee deadline" else "Insufficient evidence")
