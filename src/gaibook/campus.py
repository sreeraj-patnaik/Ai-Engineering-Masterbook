"""Small controlled vocabulary lab. Scope comes from the caller, never the model."""
from dataclasses import dataclass
import json
from pathlib import Path
import re
import sqlite3
from urllib.request import Request, urlopen


@dataclass(frozen=True)
class Principal:
    tenant: str
    role: str


def build(db: sqlite3.Connection, source: Path):
    rows = json.loads(source.read_text(encoding="utf-8"))
    with db:
        db.execute("CREATE TABLE IF NOT EXISTS notices "
                   "(id TEXT PRIMARY KEY, tenant TEXT, audience TEXT, topic TEXT, body TEXT)")
        db.execute("DELETE FROM notices")
        db.executemany("INSERT INTO notices VALUES (:id,:tenant,:audience,:topic,:text)", rows)


def words(text):
    terms = re.findall(r"\w+", text.casefold())
    return {{"fees": "fee", "payment": "fee"}.get(t, t) for t in terms}


def retrieve(db, user, query):
    if not user.tenant or user.role not in {"student", "staff"}:
        return []
    rows = db.execute("SELECT id, topic, body FROM notices WHERE tenant=? "
                      "AND (audience='public' OR ?='staff') ORDER BY id",
                      (user.tenant, user.role))
    terms = words(query)
    ranked = [(len(terms & words(body)), key, body)
              for key, topic, body in rows if topic in terms]
    return sorted(ranked, key=lambda row: (-row[0], row[1]))


def evidence(db, user, query):
    hits = retrieve(db, user, query)
    terms = words(query)
    intents = terms & {"deadline", "closes"}
    if len(hits) != 1 or len(intents) != 1 or not intents <= words(hits[0][2]):
        return None
    # Restrict this toy task to a known question vocabulary.
    allowed = {"the", "when", "what", "is", "does", "a", "at", "for",
               "fee", "project", "library", "payroll", "deadline", "closes"}
    if terms - allowed:
        return None
    if len(terms & {"fee", "project", "library", "payroll"}) != 1:
        return None
    return hits[0][1:]


def ollama(system, data, schema):
    request = {"model": "gemma3:4b", "format": schema, "stream": False,
               "options": {"temperature": 0, "num_predict": 90, "num_ctx": 1024},
               "messages": [{"role": "system", "content": system},
                            {"role": "user", "content": json.dumps(data)}]}
    call = Request("http://127.0.0.1:11434/api/chat", json.dumps(request).encode(),
                   {"Content-Type": "application/json"})
    with urlopen(call, timeout=60) as response:
        return json.loads(json.load(response)["message"]["content"])


def answer(db, user, query, generator=None):
    item = evidence(db, user, query)
    if item is None:
        return "Insufficient evidence"
    key, text = item
    if generator is not None:
        result = generator("Quote the exact complete evidence sentence including punctuation.",
                           {"question": query, "evidence": text},
                           {"type": "object", "properties": {"quote": {"type": "string"}},
                            "required": ["quote"]})
        if result != {"quote": text}:
            return "Insufficient evidence"
    return f"{text} [{key}]"


def agent(db, user, question, policy, budget=3):
    """Only one read capability. The policy cannot supply SQL, scope or final prose."""
    history = []
    found = None
    for _ in range(min(3, max(0, budget))):
        proposal = policy(question, tuple(history))
        if not isinstance(proposal, dict) or set(proposal) != {"action"}:
            return "invalid proposal", history
        action = proposal["action"]
        if action == "finish":
            return (found or "Insufficient evidence"), history
        if action != "lookup":
            return "denied", history
        if history:
            return "repeated action", history
        found = answer(db, user, question)
        history.append(found)
    return "budget exhausted", history


def local_policy(question, history):
    return ollama("Choose lookup once. If an observation exists, choose finish.",
                  {"question": question, "observations": list(history)},
                  {"type": "object", "properties": {
                      "action": {"type": "string", "enum": ["lookup", "finish"]}},
                   "required": ["action"]})
