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
python3.12 -m unittest -v
```

## Live API run

Install uv and set OPENAI_API_KEY in your environment. Live requests incur charges. Override the default model with OPENAI_MODEL.

```sh
uv run main.py --submit
# Replace BATCH_ID with the returned ID
uv run main.py --status BATCH_ID
```

[Experiment notes (KO)](docs/00-research-plan.md) · [OpenAI Batch API](https://developers.openai.com/api/docs/guides/batch)
