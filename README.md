# Generative AI and Agentic AI Engineering
### From First Principles to Production Systems

Practice files for the 16-unit PDF. Click a row to open the matching folder. The chapter numbers follow the longer course. Everything uses synthetic data. The core path requires no payment, API key or GPU.

## Run the first three labs

From the folder containing pyproject.toml, install the locked groups once with [uv](https://docs.astral.sh/uv/). Python 3.12 is required. The first setup downloads packages including CPU PyTorch.

```powershell
uv sync --locked --group ai --group apps
.\.venv\Scripts\Activate.ps1
python Unit-01-Python/Chapter-01/first_steps.py
python Unit-02-Math/Chapter-07/vectors.py
python Unit-03-ML/Chapter-11/compare.py
```

On Linux or WSL replace the activation line with `source .venv/bin/activate`. If activation is unavailable, use `uv run --locked --group ai --group apps python` in place of `python`. Keep both groups when syncing.

## Textbook labs

| Unit | Open the folder | Program |
|---|---|---|
| 01   Python | [The Python you actually need](Unit-01-Python) | Start with first_steps.py |
| 02   Mathematics | [Vectors, scores and probabilities](Unit-02-Math/Chapter-07) | vectors.py |
| 03   Machine learning | [How to judge a model](Unit-03-ML/Chapter-11) | compare.py |
| 03   Deep learning | [Build a neural network twice](Unit-03-ML/Chapter-12) | numpy_net.py, then torch_net.py |
| 04   Language | [How words become inputs](Unit-04-NLP/Chapter-16) | tickets.py |
| 05   Transformers | [Build a miniature GPT](Unit-05-Transformers/Chapter-23) | tiny_gpt.py |
| 06   Inference | [Talk to a local language model](Unit-06-Inference/Chapter-29) | chat.py |
| 07   Adaptation | [What fine-tuning changes](Unit-07-Adaptation/Chapter-31) | adapter.py |
| 08   Search | [How to rank documents](Unit-08-Search/Chapter-33) | search.py |
| 09   Retrieval | [Ask a question and show the evidence](Unit-09-RAG/Chapter-36) | ask.py |
| 10   LangChain | [When to bring in a framework](Unit-10-LangChain/Chapter-39) | chain.py |
| 11   Agents | [Design a bounded agent](Unit-11-Agents/Chapter-41) | agent.py |
| 12   LangGraph | [Pause a research workflow](Unit-12-LangGraph/Chapter-45) | review.py |
| 13   Evaluation | [Measure the right failure](Unit-13-Evaluation/Chapter-46) | evaluate.py |
| 14   Security | [Keep authority outside the model](Unit-14-Security/Chapter-48) | boundaries.py |
| 15   Service | [Serve the assistant locally](Unit-15-Service/Chapter-50) | service.py |
| 16   Generative models | [From text to images and sound](Unit-16-Generative/Chapter-53) | noise.py |

The [five notices](Unit-09-RAG/Chapter-36/notices.json) and all other practice inputs are fictional. Units 09–15 reuse the [scoped lookup and policy code](src/gaibook/campus.py). Use `--live` only with chat.py, ask.py or agent.py when the local Ollama server has gemma3:4b installed. The default examples work offline after setup. The generation scripts use no external provider.

### Python experiments

| Chapter | What to try |
|---|---|
| 01 | [First steps](Unit-01-Python/Chapter-01/first_steps.py) and [environment selection](Unit-01-Python/Chapter-01/check_python.py) |
| 02 | [Rank a set of scores](Unit-01-Python/Chapter-02/rank.py) and [compare copies](Unit-01-Python/Chapter-02/copy_experiment.py) |
| 03 | [Follow function calls](Unit-01-Python/Chapter-03/trace_calls.py) and [read multilingual notices](Unit-01-Python/Chapter-03/find_notice.py) |
| 04 | [Convert a file](Unit-01-Python/Chapter-04/export_notices.py) with `notice-export Unit-01-Python/Chapter-04/sample.txt out.json --campus East`. Successful runs replace the destination. |
| 05 | [Diagnose the expected exception](Unit-01-Python/Chapter-05/diagnose.py) and [verify the repair](tests/unit/test_export.py) |
| 06 | [Compare execution strategies](Unit-01-Python/Chapter-06/measure.py) and [reproduce a busy port](Unit-01-Python/Chapter-06/port_probe.py) |

### Checks and limits

Run `python -m pytest -q` for 35 foundation tests. Each AI lab is a separate experiment. The model examples print measured results and some include assertions. For the API, run `python Unit-15-Service/Chapter-50/service.py` to exercise three local requests. The demo uses a fixed synthetic student identity and is unsuitable for public deployment.

The CPU labs were checked on Windows 11. The Linux route and Docker container runtime remain unverified. The Compose file was validated. See the [practice challenges and worked answers](practice.md) after trying the exercises.
