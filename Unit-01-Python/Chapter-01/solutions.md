# Chapter 01 · Answers

## Practice

1. The prefix mismatch returns 2. Run the same process again with the real expected environment. The harness in tests/integration/test_batch01.py checks both outcomes with the launcher unavailable.
2. Run the following inside each process. If the prefix differs, select the matching interpreter. If only the import location differs, look for an old wheel, an editable installation or a local module with the same name.

```python
import sys
import gaibook

print(sys.executable)
print(sys.prefix)
print(gaibook.__file__)
```

## Assessment

1. The prefix differs from the base prefix. This is evidence of a virtual environment but does not identify the intended one.
2. python -m pip loads pip under the interpreter you selected. A bare pip launcher can target another interpreter.
3. A correct environment can lack the project wheel, or a dependency inside the module can be absent. Run the import from another folder. The integration tests do this with isolated mode enabled.
