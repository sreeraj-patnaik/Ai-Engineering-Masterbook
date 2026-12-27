from contextlib import closing
from pathlib import Path
import sqlite3
from langchain_core.runnables import RunnableLambda
from gaibook.campus import Principal, answer, build

source = Path(__file__).resolve().parents[2] / "Unit-09-RAG/Chapter-36/notices.json"
with closing(sqlite3.connect(":memory:")) as db:
    build(db, source)
    student = Principal("East", "student")

    def lookup(question):
        return answer(db, student, question)

    pipeline = RunnableLambda(str.strip) | RunnableLambda(lookup)
    for query in [" fee deadline ", "payroll deadline"]:
        direct = lookup(query.strip())
        result = pipeline.invoke(query)
        assert direct == result
        print(result)
