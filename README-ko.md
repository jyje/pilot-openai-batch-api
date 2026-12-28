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
python3.12 -m unittest -v
```

## 실제 API 실행

uv를 설치하고 환경 변수 `OPENAI_API_KEY`를 설정하세요. 실제 요청에는 비용이 발생합니다. 모델은 `OPENAI_MODEL`로 변경할 수 있습니다.

```sh
uv run main.py --submit
# Replace BATCH_ID with the returned ID
uv run main.py --status BATCH_ID
```

[실험 기록](docs/00-research-plan.md) · [OpenAI Batch API](https://developers.openai.com/api/docs/guides/batch)
