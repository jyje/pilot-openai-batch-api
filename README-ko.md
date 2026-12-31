<div align="center">

# 🚀 OpenAI Batch API

장애 점검, CI 라우팅, 릴리스 노트, 티켓 추출을 비동기 배치 추론으로 검증합니다.

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB)](https://www.python.org/)
[![OpenAI model](https://img.shields.io/badge/OpenAI-gpt--6--luna-10A37F)](https://developers.openai.com/api/docs/models/gpt-6-luna)
[![Jupyter](https://img.shields.io/badge/Notebooks-Jupyter-F37626)](https://jupyter.org/)
[![uv](https://img.shields.io/badge/Dependencies-uv-6B4FBB)](https://docs.astral.sh/uv/)

[English](README.md) · [한국어](README-ko.md) · [예제 노트북](#실제-사용-사례) · [전체 검증](#전체-실제-api-검증) · [공개 인덱스](https://github.com/jyje/pilot-openai-llm/blob/main/verification/README.md#published-verification-index)

<!-- verification:latest:start -->
**4/4** 사례 통과 · [최신 성공 CI](https://github.com/jyje/pilot-openai-batch-api/actions/runs/52930897554/attempts/1) · [공개 보고서](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52930897554-1)
<!-- verification:latest:end -->

</div>

## 실제 사용 사례

- [01 Kubernetes 장애별 첫 점검](src/notebooks/01-triage.ipynb) · [Python](src/case01_triage/sample.py)
- [02 CI 실패 로그 라우팅](src/notebooks/02-ci.ipynb) · [Python](src/case02_ci/sample.py)
- [03 커밋에서 한국어 릴리스 노트 생성](src/notebooks/03-release.ipynb) · [Python](src/case03_release/sample.py)
- [04 지원 티켓에서 서비스와 증상 추출](src/notebooks/04-tickets.ipynb) · [Python](src/case04_tickets/sample.py)

모든 노트북이 공통 [Python 실행 코드](src/report.py)를 사용합니다. 모의 응답으로 먼저 실행하고 실제 API 응답과 비교하세요.

```bash
cd src
uv sync --extra notebook
uv run pytest -q
uv run python report.py 2
uv run --extra notebook jupyter lab notebooks
```

## [Live notebooks](https://github.com/jyje/pilot-openai-batch-api/actions/workflows/live.yml)

1. 저장소 Actions Secret `OPENAI_API_KEY`를 교체하세요. 키를 셀이나 실행 입력에 붙여 넣지 마세요.
2. Run workflow에서 main과 사례 번호를 선택하세요. preview는 무료이고 `submit`는 과금됩니다.
3. result 아티팩트의 노트북에서 batch_id를 복사한 후 같은 사례로 collect를 실행하세요. 완료 전에는 collect만 반복하세요. submit을 재실행하면 새 작업이 생성됩니다.

실행된 노트북은 Actions 아티팩트로 14일간 보관됩니다. 공개 저장소이므로 공개 가능한 합성 데이터만 사용하세요. publish를 선택하면 완료된 유료 결과를 별도 results 브랜치에 게시합니다. 기본 CI는 키가 없어도 실행됩니다.

```bash
# Billable CLI example from src/
uv run python report.py 2 --mode submit
uv run python report.py 2 --mode collect --batch-id batch_REPLACE
```

gpt-6-luna · short context, USD / 1M tokens · input 0.10 · cache read 0.01 · 30m write 0.125 · output 0.50 · Batch × 0.5

[Pricing](https://developers.openai.com/api/docs/pricing) · 2026-12-29 · 토큰 사용량 기반 추정치이며 실제 청구액과 차이가 날 수 있습니다.

## 전체 실제 API 검증

[GitHub Actions](https://github.com/jyje/pilot-openai-batch-api/actions/workflows/live-verification.yml)에서 4개 사례를 실제 OpenAI API로 실행합니다. 실행 요약의 영구 보고서에서 전체 입력, 실제 응답, reasoning 요약 제공 여부, 판정 기준을 확인할 수 있습니다.

이전 실행은 [01번 오프라인 미리보기](https://github.com/jyje/pilot-openai-batch-api/actions/runs/52410123397)을 다뤘습니다. 전체 워크플로에서는 모든 사례를 같은 기록 형식으로 다시 실행합니다. [검증 방법](https://github.com/jyje/pilot-openai-llm/tree/main/verification)

새 추론을 제출하려면 `batch_id`를 비워 둔 채 실행합니다. 오래 걸리는 Batch를 이어서 확인하거나 완료된 응답을 다시 판정하려면 해당 `batch_id`를 지정합니다. 결과를 회수하기 전에 보관된 모든 요청이 현재 공개 예제와 일치하는지 비교합니다.

### 실제 Batch 결과 인용

표에는 [이전 성공 보고서](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52428555884-1)의 결과를 인용했습니다. 인용한 실행의 요청과 응답 12건은 해당 보고서에서 확인할 수 있습니다.

| 사례 | 예제 입력 | 실제 응답 | 통과 근거 |
|---|---|---|---|
| 01 장애 1차 점검 | `ImagePullBackOff` | Run `kubectl describe pod <pod-name> -n <namespace>` and check the **Events** section for the image-pull error. This is read-only. | 이미지 가져오기 실패를 읽기 전용으로 점검합니다. |
| 02 CI 실패 라우팅 | `pytest assertion failed` | `quality` | 기대한 담당 팀 값과 일치했습니다. |
| 03 릴리스 노트 | `feat: add CSV export` | CSV 내보내기 기능을 추가했습니다. | 변경 내용을 보존한 한국어 한 줄입니다. |
| 04 티켓 정보 추출 | `checkout returns 503 after deploy` | `{"service":"checkout","symptom":"Returns 503 after deploy"}` | 기대한 JSON 필드 2개와 상태 코드가 들어 있습니다. |

**실패한 판정.** `search indexing is delayed`에 모델은 `{"service":"Search","symptom":"Indexing is delayed"}`를 반환했습니다. 최초 CI는 `search` 소문자만 허용해 실패했습니다. 보관된 입력을 대조한 뒤, 같은 실제 응답에 서비스 식별자의 대소문자를 무시하는 기준을 적용해 통과했습니다. [최초 실패 기록](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52426962147-1#case-04)

별도 Batch는 CI 수집 제한 시간까지 **응답 12건 중 0건을 회수**했습니다. 해당 실행은 채점할 모델 출력이 없는 수집 실패로 기록됐습니다. [별도 Batch 실행](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52427635560-1)

이후 같은 Batch의 요청 12건이 모두 완료됐고, 재수집 CI에서 **4개 사례 전부** 통과했습니다. OOMKilled 응답은 `kubectl describe pod <pod-name> -n <namespace>`를 실행해 `Reason: OOMKilled`를 확인하라고 제안했습니다. 수정된 기준은 이 읽기 전용 종료 원인 확인을 인정합니다. [재수집 CI 검증 기록](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52725049396-1#case-01)
