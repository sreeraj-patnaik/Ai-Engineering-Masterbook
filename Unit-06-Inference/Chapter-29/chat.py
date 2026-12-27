"""Default is offline. Use --live only with an installed local gemma3:4b model."""
import argparse
import json
from urllib.request import Request, urlopen

QUESTION = "The fictional notice says the fee deadline is Friday. Which day is it?"
SCHEMA = {"type": "object", "properties": {"day": {"type": "string"}},
          "required": ["day"], "additionalProperties": False}


def replay(question):
    if question != QUESTION:
        raise ValueError("No recording for this input")
    return '{"day":"Friday"}'


def local(question):
    payload = {"model": "gemma3:4b", "stream": False, "format": SCHEMA,
               "messages": [{"role": "system", "content": "Return one day in JSON."},
                            {"role": "user", "content": question}],
               "options": {"temperature": 0, "num_predict": 40, "num_ctx": 1024}}
    req = Request("http://127.0.0.1:11434/api/chat", json.dumps(payload).encode(),
                  {"Content-Type": "application/json"})
    with urlopen(req, timeout=90) as response:
        return json.load(response)["message"]["content"]


def ask(provider, question):
    value = json.loads(provider(question))
    if not isinstance(value, dict) or set(value) != {"day"} or not isinstance(value["day"], str):
        raise ValueError("Expected one day string")
    if value["day"] not in "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split():
        raise ValueError("Unknown weekday")
    return value["day"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    live = parser.parse_args().live
    print("local" if live else "fixture", ask(local if live else replay, QUESTION))
