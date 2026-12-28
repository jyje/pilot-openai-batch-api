import argparse
import json
import os
from importlib import import_module

CASES = ["case01_triage", "case02_ci", "case03_release", "case04_tickets"]
MODEL = "gpt-6-luna"


def preview(case):
    instruction, items, _ = sample(case)
    return [
        {
            "custom_id": f"case{case}-{i}",
            "method": "POST",
            "url": "/v1/responses",
            "body": {
                "model": MODEL,
                "input": instruction + "\n" + item,
                "reasoning": {"effort": "none"},
                "max_output_tokens": 512,
            },
        }
        for i, item in enumerate(items)
    ]


def execute(case, client, mode, batch_id):
    _, items, expected = sample(case)
    if not client:
        return {"rows": [{"source": x, "answer": y} for x, y in zip(items, expected, strict=True)]}
    tag = {"pilot": CASES[case - 1]}
    if mode == "submit" and not batch_id:
        payload = "".join(json.dumps(r) + "\n" for r in preview(case))
        f = client.files.create(file=("requests.jsonl", payload.encode()), purpose="batch")
        job = client.batches.create(
            input_file_id=f.id, endpoint="/v1/responses", completion_window="24h", metadata=tag
        )
        return {"batch_id": job.id, "status": job.status}
    if mode != "collect" or not batch_id.startswith("batch_"):
        raise ValueError("Use submit without an ID or collect with the original batch ID")
    job = client.batches.retrieve(batch_id)
    if job.metadata != tag:
        raise ValueError("Wrong case or unrelated batch")
    outputs = {}
    for fid in [job.output_file_id, job.error_file_id]:
        if fid:
            for line in client.files.content(fid).text.splitlines():
                entry = json.loads(line)
                outputs[entry["custom_id"]] = entry
    rows = []
    for i, request in enumerate(preview(case)):
        key = request["custom_id"]
        body = (outputs.get(key, {}).get("response") or {}).get("body") or {}
        text = " ".join(
            p["text"]
            for o in body.get("output", [])
            for p in o.get("content", [])
            if p["type"] == "output_text"
        )
        row = {
            "source": items[i],
            "answer": text or ("failed" if key in outputs else "unavailable"),
        }
        u = body.get("usage")
        if u:
            row.update(
                usage(
                    u["input_tokens"],
                    (u.get("input_tokens_details") or {}).get("cached_tokens", 0),
                    u["output_tokens"],
                    True,
                    (u.get("input_tokens_details") or {}).get("cache_write_tokens") or 0,
                )
            )
        if case == 2:
            row["matches_team"] = text.strip().lower() == expected[i]
        if case == 4:
            try:
                row["valid_fields"] = set(json.loads(text)) == {"service", "symptom"}
            except (ValueError, TypeError):
                row["valid_fields"] = False
        rows.append(row)
    return {
        "status": job.status,
        "turnaround_seconds": job.completed_at - job.created_at if job.completed_at else None,
        "rows": rows,
    }


def sample(case):
    return import_module(CASES[case - 1] + ".sample").DATA


def usage(tokens, cached=0, output=0, batch=False, writes=0):
    # USD per million tokens, standard rates. Batch text jobs use a 50% discount.
    price = (
        tokens * 0.02
        if MODEL.startswith("text-embedding")
        else (tokens - cached - writes) * 0.10 + cached * 0.01 + writes * 0.125 + output * 0.50
    )
    return {
        "cache_write_tokens": writes,
        "input_tokens": tokens,
        "cached_tokens": cached,
        "output_tokens": output,
        "estimated_usd": round(price * (0.5 if batch else 1) / 1e6, 10),
    }


def run(case, mode="offline", batch_id=""):
    client = None
    if mode != "offline":
        key = os.getenv("OPENAI_API_KEY", "").strip()
        if not key or key == "DUMMY_REPLACE_ME":
            raise ValueError("Replace the placeholder OPENAI_API_KEY before a live run")
        from openai import OpenAI

        client = OpenAI(max_retries=0, timeout=60)
    return dict(case=case, model=MODEL, mode=mode, **execute(case, client, mode, batch_id))


def summarize(result):
    rows = result.get("rows", [])
    if result["mode"] == "offline":
        print("모의 결과 · API 비용 없음")
    measured = [r for r in rows if "estimated_usd" in r]
    if measured:
        print(
            f"Estimated USD (reported usage only): {sum(r['estimated_usd'] for r in measured):.10f}"
        )
    for group in sorted({r["group"] for r in rows if "group" in r}):
        subset = [r for r in rows if r.get("group") == group]
        tokens = sum(r.get("input_tokens", 0) for r in subset)
        if tokens:
            print(
                group,
                "cached share",
                format(sum(r["cached_tokens"] for r in subset) / tokens, ".1%"),
            )
    if rows and "correct" in rows[0]:
        print("Top-1", sum(r["correct"] for r in rows), "/", len(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("case", type=int, choices=range(1, 5))
    parser.add_argument(
        "--mode", choices=["offline", "live", "submit", "collect"], default="offline"
    )
    parser.add_argument("--batch-id", default="")
    args = parser.parse_args()
    data = run(args.case, args.mode, args.batch_id)
    print(json.dumps(data, ensure_ascii=False, indent=2))
    summarize(data)
