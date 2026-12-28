<div align="center">

# 🚀 OpenAI Batch API

![Python](https://img.shields.io/badge/Python-3.12-blue) ![uv](https://img.shields.io/badge/uv-project-purple)

[English](README.md) · [한국어](README-ko.md)

</div>

Kubernetes 이벤트 3건을 JSONL로 미리 봅니다. 한 번만 제출하고 출력된 ID로 상태와 결과를 조회하세요.

## 오프라인 미리보기와 테스트

```sh
cd src
python3.12 main.py
uv sync --extra notebook
uv run pytest -q
```

## 실제 API 실행

uv를 설치하고 환경 변수 `OPENAI_API_KEY`를 설정하세요. 실제 요청에는 비용이 발생합니다. 모델은 `OPENAI_MODEL`로 변경할 수 있습니다.

```sh
uv run main.py --submit
# Replace BATCH_ID with the returned ID
uv run main.py --status BATCH_ID
```

[실험 기록](docs/00-research-plan.md) · [OpenAI Batch API](https://developers.openai.com/api/docs/guides/batch)

<!-- case -->
## Kubernetes 장애 이벤트 일괄 분류

[주피터에서 실행](src/notebooks/01-triage.ipynb) · [Python](src/case01_triage/main.py) · [CI](https://github.com/jyje/pilot-openai-batch-api/actions/workflows/ci.yml)

```sh
# From src/
uv run --extra notebook jupyter lab notebooks/01-triage.ipynb
```

기본값은 모의 응답입니다. 실제 호출은 OPENAI_API_KEY를 환경 변수로 설정한 뒤 LIVE를 True로 바꾸세요. 노트북 실행 결과에 키를 저장하지 마세요.
