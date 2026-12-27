# Chapter 02 · Answers

## Practice

```python
from copy import deepcopy
from gaibook.foundations.ownership import build_request

def add(topic, history=None):
    result = [] if history is None else history.copy()
    result.append(topic)
    return result

source = ["old"]
assert add("new", source) == ["old", "new"]
assert source == ["old"]
assert add("first") == ["first"]
assert add("second") == ["second"]

shared = ["old"]
tags = {"today": shared, "tomorrow": shared}
one, two = build_request(tags), deepcopy(tags)
one["today"].append("new")
two["today"].append("new")
assert one["tomorrow"] == ["old"]
assert two["tomorrow"] == ["old", "new"]
assert shared == ["old"]
```

The comprehension allocates independently per key. deepcopy preserves the original sharing relationship within its new graph. Choose the contract before the copying mechanism.

## Assessment

1. A shallow copy creates an outer container and retains references to the existing children.
2. Default values are created when the function definition executes. They persist across calls to that function object.
3. Five keys and nine string references mean five new lists, nine element references copied and one new dictionary. The work is O(K + L). The counterexample in test_ownership.py proves the faulty default fails isolation in either test order.
