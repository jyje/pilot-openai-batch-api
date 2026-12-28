<div align="center">

# 🚀 OpenAI Batch API

![Python](https://img.shields.io/badge/Python-3.12-blue) ![uv](https://img.shields.io/badge/uv-project-purple)

[English](README.md) · [한국어](README-ko.md)

</div>

Preview three Kubernetes events as JSONL. Submit once and reuse the printed ID to inspect results.

## Offline preview and tests

```sh
cd src
python3.12 main.py
uv sync --extra notebook
uv run pytest -q
```

## Live API run

Install uv and set OPENAI_API_KEY in your environment. Live requests incur charges. Override the default model with OPENAI_MODEL.

```sh
uv run main.py --submit
# Replace BATCH_ID with the returned ID
uv run main.py --status BATCH_ID
```

[Experiment notes (KO)](docs/00-research-plan.md) · [OpenAI Batch API](https://developers.openai.com/api/docs/guides/batch)

<!-- case -->
## Batch triage of Kubernetes events

[Run in Jupyter](src/notebooks/01-triage.ipynb) · [Python](src/case01_triage/main.py) · [CI](https://github.com/jyje/pilot-openai-batch-api/actions/workflows/ci.yml)

```sh
# From src/
uv run --extra notebook jupyter lab notebooks/01-triage.ipynb
```

Offline examples use fixtures. Set OPENAI_API_KEY before starting Jupyter and switch LIVE to True for billable requests. Keep credentials out of cells.
