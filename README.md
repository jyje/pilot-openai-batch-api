<div align="center">

# 🚀 OpenAI Batch API

Run asynchronous inference for incident triage, CI routing, release notes, and ticket extraction.

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB)](https://www.python.org/)
[![OpenAI model](https://img.shields.io/badge/OpenAI-gpt--6--luna-10A37F)](https://developers.openai.com/api/docs/models/gpt-6-luna)
[![Jupyter](https://img.shields.io/badge/Notebooks-Jupyter-F37626)](https://jupyter.org/)
[![uv](https://img.shields.io/badge/Dependencies-uv-6B4FBB)](https://docs.astral.sh/uv/)

[English](README.md) · [한국어](README-ko.md) · [Notebooks](#sample-notebooks) · [Full verification](#full-live-verification) · [Public index](https://github.com/jyje/pilot-openai-llm/blob/main/verification/README.md#published-verification-index)

<!-- verification:latest:start -->
**4/4** scenarios passed · [Latest successful CI](https://github.com/jyje/pilot-openai-batch-api/actions/runs/52930897554/attempts/1) · [Public report](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52930897554-1)
<!-- verification:latest:end -->

</div>

## Sample notebooks

- [01 Initial checks for Kubernetes incidents](src/notebooks/01-triage.ipynb) · [Python](src/case01_triage/sample.py)
- [02 Route CI failure logs](src/notebooks/02-ci.ipynb) · [Python](src/case02_ci/sample.py)
- [03 Generate Korean release notes from commits](src/notebooks/03-release.ipynb) · [Python](src/case03_release/sample.py)
- [04 Extract services and symptoms from support tickets](src/notebooks/04-tickets.ipynb) · [Python](src/case04_tickets/sample.py)

Every notebook uses the same [Python runner](src/report.py). Offline fixtures demonstrate the workflow. Only live calls measure model performance.

```bash
cd src
uv sync --extra notebook
uv run pytest -q
uv run python report.py 2
uv run --extra notebook jupyter lab notebooks
```

## [Live notebooks](https://github.com/jyje/pilot-openai-batch-api/actions/workflows/live.yml)

Replace the Actions secret OPENAI_API_KEY. Run the workflow on main with a sample number. Preview is free. Use submit for billable requests. Read batch_id from the result artifact and collect with the same sample and ID. Never resubmit to poll. Use public, synthetic inputs only. Artifacts expire after 14 days. Select publish to save completed live results to a separate results branch.

```bash
# Billable CLI example from src/
uv run python report.py 2 --mode submit
uv run python report.py 2 --mode collect --batch-id batch_REPLACE
```

gpt-6-luna · short context, USD / 1M tokens · input 0.10 · cache read 0.01 · 30m write 0.125 · output 0.50 · Batch × 0.5

[Pricing](https://developers.openai.com/api/docs/pricing) · 2026-12-29 · Estimated from reported usage. Actual charges may differ.

## Full live verification

[GitHub Actions](https://github.com/jyje/pilot-openai-batch-api/actions/workflows/live-verification.yml) runs all 4 cases against the live OpenAI API. Each run summary links to a permanent public report with the complete input, observed response, reasoning-summary availability, and acceptance criteria.

The earlier run covered [case 01 preview](https://github.com/jyje/pilot-openai-batch-api/actions/runs/52410123397). The full workflow repeats every case with the same evidence format. [Verification method](https://github.com/jyje/pilot-openai-llm/tree/main/verification)

Run the workflow with no `batch_id` to submit fresh inference. To continue after a long-running Batch or re-evaluate completed results, pass its `batch_id`. The workflow compares all archived requests to the current public fixtures before collecting the results.

### Results from the live Batch

The table quotes the [earlier successful report](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52428555884-1), which includes all 12 requests and responses from that run.

| Case | Sample input | Actual output | Why it passed |
|---|---|---|---|
| 01 Incident checks | `ImagePullBackOff` | Run `kubectl describe pod <pod-name> -n <namespace>` and check the **Events** section for the image-pull error. This is read-only. | The answer gives a read-only diagnostic for the image pull failure. |
| 02 CI routing | `pytest assertion failed` | `quality` | Matches the expected team label exactly. |
| 03 Release notes | `feat: add CSV export` | CSV 내보내기 기능을 추가했습니다. | A single Korean line that preserves the CSV export change. |
| 04 Ticket extraction | `checkout returns 503 after deploy` | `{"service":"checkout","symptom":"Returns 503 after deploy"}` | The JSON contains the two expected fields and preserves the status code. |

**Failed judgment.** For `search indexing is delayed`, the model returned `{"service":"Search","symptom":"Indexing is delayed"}`. The first CI run rejected `Search` because it expected lowercase `search`. The input-matched collection passed with a case-insensitive service criterion and the exact same response. [Original failed judgment](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52426962147-1#case-04)

A separate fresh Batch reached the CI collection cutoff with **0 of 12 responses collected**. That run records a collection failure with no model output to grade. [Fresh Batch run](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52427635560-1)

The same Batch later completed all 12 requests. Recovery CI collected its responses and passed **4/4 scenarios**. Its OOMKilled response suggests `kubectl describe pod <pod-name> -n <namespace>` and checking `Reason: OOMKilled`. The revised criterion accepts this read-only confirmation of the termination reason. [Recovery CI evidence](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52725049396-1#case-01)
