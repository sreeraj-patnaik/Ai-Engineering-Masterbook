# Generative AI and Agentic AI Engineering
### From First Principles to Production Systems

Read the chapter in the PDF, then pick its exercise here. Each row links to the program you run, the implementation you can inspect and a worked solution.

## Unit 01 · Python engineering

| Chapter | Run the experiment | Inspect the code | Check your work |
|---|---|---|---|
| **01** · Which Python is running? | [Check your interpreter](Unit-01-Python/Chapter-01/check_python.py) | [Environment report](src/gaibook/foundations/environment.py) | [Solution](Unit-01-Python/Chapter-01/solutions.md) |
| **02** · Why two requests share one list | [Compare copies](Unit-01-Python/Chapter-02/copy_experiment.py) | [Request builder](src/gaibook/foundations/ownership.py) | [Solution](Unit-01-Python/Chapter-02/solutions.md) |
| **03** · A streaming reader with explicit contracts | [Find a notice](Unit-01-Python/Chapter-03/find_notice.py) | [Reader and filters](src/gaibook/foundations/notices.py) | [Solution](Unit-01-Python/Chapter-03/solutions.md) |

**Chapter 03 dataset** · [Three fictional campus notices in Telugu and English](Unit-01-Python/Chapter-03/notices.txt). The blank line is intentional. The fixture is [CC0](https://creativecommons.org/publicdomain/zero/1.0/).

## Run the first three labs

Use Python 3.12 and [uv](https://docs.astral.sh/uv/). No GPU, API key or external dataset is required. The first setup downloads the tools needed for installation and testing.

If you already downloaded the ZIP, extract it and open the folder containing this README. Otherwise, clone it once.

```text
git clone https://github.com/sreeraj-patnaik/Ai-Engineering-Masterbook.git
cd Ai-Engineering-Masterbook
```

These commands work in PowerShell and Bash. Run them from the repository root.

```text
uv sync --locked
uv run --locked python Unit-01-Python/Chapter-01/check_python.py --expect .venv
uv run --locked python Unit-01-Python/Chapter-02/copy_experiment.py
uv run --locked python -X utf8 Unit-01-Python/Chapter-03/find_notice.py
```

| Chapter | What to look for |
|---|---|
| 01 | The prefix points to your project’s `.venv`. A uv environment can report `pip = absent`. |
| 02 | The alias and shallow copy contain `late`. The deep copy and request keep only `fees`. |
| 03 | The first match is `N02 ఫీజు deadline is Friday.` and the list of visited matches is `['N02']`. |

**Try a change.** Replace `"deadline"` with `"project"` in Chapter 03 and predict which ID will appear. Restore the original term before running the tests.

<details>
<summary>Use Python and pip without uv</summary>

Use CPython 3.12. Choose the commands for your operating system. Run the project install again after changing the shared package in src.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --require-hashes -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pip install --no-build-isolation .
.\.venv\Scripts\python.exe Unit-01-Python/Chapter-01/check_python.py --expect .venv
.\.venv\Scripts\python.exe Unit-01-Python/Chapter-02/copy_experiment.py
.\.venv\Scripts\python.exe -X utf8 Unit-01-Python/Chapter-03/find_notice.py
```

**Linux or WSL**

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install --require-hashes -r requirements-dev.txt
.venv/bin/python -m pip install --no-build-isolation .
.venv/bin/python Unit-01-Python/Chapter-01/check_python.py --expect .venv
.venv/bin/python Unit-01-Python/Chapter-02/copy_experiment.py
.venv/bin/python -X utf8 Unit-01-Python/Chapter-03/find_notice.py
```

</details>

## Check your installation

Run `uv run --locked python -m pytest -q`. If using pip, run `.\.venv\Scripts\python.exe -m pytest -q` on Windows or `.venv/bin/python -m pytest -q` on Linux. The first three chapters have **21 tests**.

If Python cannot import gaibook, finish setup at the root of the downloaded project and rerun the command with that environment’s Python. Download the complete repository so the scripts can import their shared code and find their data.
