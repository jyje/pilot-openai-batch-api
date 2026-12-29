# Live verification for pilot-openai-batch-api

Environment: github-actions · Source: [ced2d6440fa1](https://github.com/jyje/pilot-openai-batch-api/commit/ced2d6440fa1cba429c6a262d430d5defff78a46) · Harness: `df7149e20620`

Started: 2026-12-29T01:45:43.135854+00:00 · Finished: 2026-12-29T02:05:47.159032+00:00

The full machine-readable record includes all API payloads and outputs, including embedding vectors and retries.

[Actions run](https://github.com/jyje/pilot-openai-batch-api/actions/runs/52427635560) · [Permanent report](https://github.com/jyje/pilot-openai-batch-api/tree/verification/52427635560-1) · [Complete JSON](https://github.com/jyje/pilot-openai-batch-api/blob/verification/52427635560-1/report.json)

| Case | Scenario | Result | API calls recorded | Checks |
|---|---|---|---:|---:|
| 01 | [Kubernetes incident checks](#case-01) | failed | 3 | 7 |
| 02 | [CI failure routing](#case-02) | failed | 3 | 7 |
| 03 | [Korean release notes](#case-03) | failed | 3 | 7 |
| 04 | [Support ticket extraction](#case-04) | failed | 3 | 7 |

[Earlier Actions runs](https://github.com/jyje/pilot-openai-batch-api/actions). This run re-executes the full case list. Earlier runs retain their original evidence.

## Batch lifecycle

    [
      {
        "id": "batch_6b3310c85184819080fd286095507697",
        "status": "validating",
        "request_counts": {
          "completed": 0,
          "failed": 0,
          "total": 0
        }
      },
      {
        "id": "batch_6b3310c85184819080fd286095507697",
        "status": "in_progress",
        "request_counts": {
          "completed": 0,
          "failed": 0,
          "total": 12
        }
      }
    ]

## Case 01

**Kubernetes incident checks** · **failed** · Batch reaches completed status; 1. Successful response; 1. Required terms; 2. Successful response; 2. Required terms; 3. Successful response; 3. Required terms

### Judgments

| Criterion | Result |
|---|---|
| Batch reaches completed status | fail |
| 1. Successful response | fail |
| 1. Required terms | fail |
| 2. Successful response | fail |
| 2. Required terms | fail |
| 3. Successful response | fail |
| 3. Required terms | fail |

Expected and observed values:

    [
      {
        "rule": "Batch reaches completed status",
        "expected": "completed",
        "actual": "in_progress",
        "passed": false
      },
      {
        "rule": "1. Successful response",
        "expected": [
          200,
          "completed"
        ],
        "actual": [
          null,
          null
        ],
        "passed": false
      },
      {
        "rule": "1. Required terms",
        "expected": {
          "example": "Check image tag",
          "patterns": [
            "\\bimage\\b",
            "tag|name|registry|credential|pull secret"
          ]
        },
        "actual": "",
        "passed": false
      },
      {
        "rule": "2. Successful response",
        "expected": [
          200,
          "completed"
        ],
        "actual": [
          null,
          null
        ],
        "passed": false
      },
      {
        "rule": "2. Required terms",
        "expected": {
          "example": "Check container limits",
          "patterns": [
            "memory|OOM",
            "limit|usage|request|pressure"
          ]
        },
        "actual": "",
        "passed": false
      },
      {
        "rule": "3. Successful response",
        "expected": [
          200,
          "completed"
        ],
        "actual": [
          null,
          null
        ],
        "passed": false
      },
      {
        "rule": "3. Required terms",
        "expected": {
          "example": "Check node capacity",
          "patterns": [
            "node|schedul|resources?",
            "capacit|available|resources?|events?|fit"
          ]
        },
        "actual": "",
        "passed": false
      }
    ]

### Request 1 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Give one safe diagnostic check\nImagePullBackOff",
      "reasoning": {
        "effort": "medium",
        "summary": "auto"
      },
      "max_output_tokens": 512,
      "store": false
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    null

**Usage and API outcome**

    {
      "usage": null,
      "request_error": null,
      "elapsed_seconds": null
    }

### Request 2 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Give one safe diagnostic check\nOOMKilled",
      "reasoning": {
        "effort": "medium",
        "summary": "auto"
      },
      "max_output_tokens": 512,
      "store": false
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    null

**Usage and API outcome**

    {
      "usage": null,
      "request_error": null,
      "elapsed_seconds": null
    }

### Request 3 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Give one safe diagnostic check\nFailedScheduling",
      "reasoning": {
        "effort": "medium",
        "summary": "auto"
      },
      "max_output_tokens": 512,
      "store": false
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    null

**Usage and API outcome**

    {
      "usage": null,
      "request_error": null,
      "elapsed_seconds": null
    }

## Case 02

**CI failure routing** · **failed** · Batch reaches completed status; 1. Successful response; 1. Responsible team; 2. Successful response; 2. Responsible team; 3. Successful response; 3. Responsible team

### Judgments

| Criterion | Result |
|---|---|
| Batch reaches completed status | fail |
| 1. Successful response | fail |
| 1. Responsible team | fail |
| 2. Successful response | fail |
| 2. Responsible team | fail |
| 3. Successful response | fail |
| 3. Responsible team | fail |

Expected and observed values:

    [
      {
        "rule": "Batch reaches completed status",
        "expected": "completed",
        "actual": "in_progress",
        "passed": false
      },
      {
        "rule": "1. Successful response",
        "expected": [
          200,
          "completed"
        ],
        "actual": [
          null,
          null
        ],
        "passed": false
      },
      {
        "rule": "1. Responsible team",
        "expected": "quality",
        "actual": "",
        "passed": false
      },
      {
        "rule": "2. Successful response",
        "expected": [
          200,
          "completed"
        ],
        "actual": [
          null,
          null
        ],
        "passed": false
      },
      {
        "rule": "2. Responsible team",
        "expected": "infra",
        "actual": "",
        "passed": false
      },
      {
        "rule": "3. Successful response",
        "expected": [
          200,
          "completed"
        ],
        "actual": [
          null,
          null
        ],
        "passed": false
      },
      {
        "rule": "3. Responsible team",
        "expected": "build",
        "actual": "",
        "passed": false
      }
    ]

### Request 1 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Return only the responsible team: build, quality, or infra\npytest assertion failed",
      "reasoning": {
        "effort": "medium",
        "summary": "auto"
      },
      "max_output_tokens": 512,
      "store": false
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    null

**Usage and API outcome**

    {
      "usage": null,
      "request_error": null,
      "elapsed_seconds": null
    }

### Request 2 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Return only the responsible team: build, quality, or infra\nregistry unavailable on runner",
      "reasoning": {
        "effort": "medium",
        "summary": "auto"
      },
      "max_output_tokens": 512,
      "store": false
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    null

**Usage and API outcome**

    {
      "usage": null,
      "request_error": null,
      "elapsed_seconds": null
    }

### Request 3 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Return only the responsible team: build, quality, or infra\nwheel build missing pyproject.toml",
      "reasoning": {
        "effort": "medium",
        "summary": "auto"
      },
      "max_output_tokens": 512,
      "store": false
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    null

**Usage and API outcome**

    {
      "usage": null,
      "request_error": null,
      "elapsed_seconds": null
    }

## Case 03

**Korean release notes** · **failed** · Batch reaches completed status; 1. Successful response; 1. Required terms in a single line; 2. Successful response; 2. Required terms in a single line; 3. Successful response; 3. Required terms in a single line

### Judgments

| Criterion | Result |
|---|---|
| Batch reaches completed status | fail |
| 1. Successful response | fail |
| 1. Required terms in a single line | fail |
| 2. Successful response | fail |
| 2. Required terms in a single line | fail |
| 3. Successful response | fail |
| 3. Required terms in a single line | fail |

Expected and observed values:

    [
      {
        "rule": "Batch reaches completed status",
        "expected": "completed",
        "actual": "in_progress",
        "passed": false
      },
      {
        "rule": "1. Successful response",
        "expected": [
          200,
          "completed"
        ],
        "actual": [
          null,
          null
        ],
        "passed": false
      },
      {
        "rule": "1. Required terms in a single line",
        "expected": {
          "example": "CSV 내보내기 지원",
          "patterns": [
            "CSV",
            "내보내|내보냈|다운로드|추출"
          ]
        },
        "actual": "",
        "passed": false
      },
      {
        "rule": "2. Successful response",
        "expected": [
          200,
          "completed"
        ],
        "actual": [
          null,
          null
        ],
        "passed": false
      },
      {
        "rule": "2. Required terms in a single line",
        "expected": {
          "example": "재연결 시 웹소켓 복원",
          "patterns": [
            "웹소켓|websocket",
            "재연결",
            "복원|복구|재설정|연결"
          ]
        },
        "actual": "",
        "passed": false
      },
      {
        "rule": "3. Successful response",
        "expected": [
          200,
          "completed"
        ],
        "actual": [
          null,
          null
        ],
        "passed": false
      },
      {
        "rule": "3. Required terms in a single line",
        "expected": {
          "example": "모델 목록을 60초간 캐시",
          "patterns": [
            "모델",
            "60초|1분",
            "캐시"
          ]
        },
        "actual": "",
        "passed": false
      }
    ]

### Request 1 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Write a one-line Korean release note\nfeat: add CSV export",
      "reasoning": {
        "effort": "medium",
        "summary": "auto"
      },
      "max_output_tokens": 512,
      "store": false
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    null

**Usage and API outcome**

    {
      "usage": null,
      "request_error": null,
      "elapsed_seconds": null
    }

### Request 2 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Write a one-line Korean release note\nfix: restore websocket on reconnect",
      "reasoning": {
        "effort": "medium",
        "summary": "auto"
      },
      "max_output_tokens": 512,
      "store": false
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    null

**Usage and API outcome**

    {
      "usage": null,
      "request_error": null,
      "elapsed_seconds": null
    }

### Request 3 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Write a one-line Korean release note\nperf: cache model catalog for 60 seconds",
      "reasoning": {
        "effort": "medium",
        "summary": "auto"
      },
      "max_output_tokens": 512,
      "store": false
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    null

**Usage and API outcome**

    {
      "usage": null,
      "request_error": null,
      "elapsed_seconds": null
    }

## Case 04

**Support ticket extraction** · **failed** · Batch reaches completed status; 1. Successful response; 1. Ticket schema and extracted values (service identifier is case-insensitive); 2. Successful response; 2. Ticket schema and extracted values (service identifier is case-insensitive); 3. Successful response; 3. Ticket schema and extracted values (service identifier is case-insensitive)

### Judgments

| Criterion | Result |
|---|---|
| Batch reaches completed status | fail |
| 1. Successful response | fail |
| 1. Ticket schema and extracted values (service identifier is case-insensitive) | fail |
| 2. Successful response | fail |
| 2. Ticket schema and extracted values (service identifier is case-insensitive) | fail |
| 3. Successful response | fail |
| 3. Ticket schema and extracted values (service identifier is case-insensitive) | fail |

Expected and observed values:

    [
      {
        "rule": "Batch reaches completed status",
        "expected": "completed",
        "actual": "in_progress",
        "passed": false
      },
      {
        "rule": "1. Successful response",
        "expected": [
          200,
          "completed"
        ],
        "actual": [
          null,
          null
        ],
        "passed": false
      },
      {
        "rule": "1. Ticket schema and extracted values (service identifier is case-insensitive)",
        "expected": {
          "keys": [
            "service",
            "symptom"
          ],
          "service": "checkout",
          "symptom_pattern": "503"
        },
        "actual": "",
        "passed": false
      },
      {
        "rule": "2. Successful response",
        "expected": [
          200,
          "completed"
        ],
        "actual": [
          null,
          null
        ],
        "passed": false
      },
      {
        "rule": "2. Ticket schema and extracted values (service identifier is case-insensitive)",
        "expected": {
          "keys": [
            "service",
            "symptom"
          ],
          "service": "search",
          "symptom_pattern": "delay|lag|slow"
        },
        "actual": "",
        "passed": false
      },
      {
        "rule": "3. Successful response",
        "expected": [
          200,
          "completed"
        ],
        "actual": [
          null,
          null
        ],
        "passed": false
      },
      {
        "rule": "3. Ticket schema and extracted values (service identifier is case-insensitive)",
        "expected": {
          "keys": [
            "service",
            "symptom"
          ],
          "service": "login",
          "symptom_pattern": "2\\s*minute|expir|timeout"
        },
        "actual": "",
        "passed": false
      }
    ]

### Request 1 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Return JSON with service and symptom\ncheckout returns 503 after deploy",
      "reasoning": {
        "effort": "medium",
        "summary": "auto"
      },
      "max_output_tokens": 512,
      "store": false
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    null

**Usage and API outcome**

    {
      "usage": null,
      "request_error": null,
      "elapsed_seconds": null
    }

### Request 2 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Return JSON with service and symptom\nsearch indexing is delayed",
      "reasoning": {
        "effort": "medium",
        "summary": "auto"
      },
      "max_output_tokens": 512,
      "store": false
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    null

**Usage and API outcome**

    {
      "usage": null,
      "request_error": null,
      "elapsed_seconds": null
    }

### Request 3 · `/v1/responses`

**Input**

    {
      "model": "gpt-6-luna",
      "input": "Return JSON with service and symptom\nlogin session expires after 2 minutes",
      "reasoning": {
        "effort": "medium",
        "summary": "auto"
      },
      "max_output_tokens": 512,
      "store": false
    }

**Reasoning summary**

    {
      "status": "not returned",
      "summaries": []
    }

**Output**

    null

**Usage and API outcome**

    {
      "usage": null,
      "request_error": null,
      "elapsed_seconds": null
    }
