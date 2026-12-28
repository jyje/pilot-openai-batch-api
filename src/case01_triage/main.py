"""Build a JSONL batch locally, submit once, then inspect by ID."""

import argparse
import json
import os

ENDPOINT = "/v1/responses"
EVENTS = ["ImagePullBackOff", "OOMKilled", "FailedScheduling"]


def build(model):
    for i, event in enumerate(EVENTS):
        yield {
            "custom_id": f"pod-{i}",
            "method": "POST",
            "url": ENDPOINT,
            "body": {
                "model": model,
                "input": f"Suggest one Kubernetes check for {event}.",
                "reasoning": {"effort": "none"},
                "max_output_tokens": 512,
            },
        }


def run(client, payload, batch_id):
    if batch_id:
        job = client.batches.retrieve(batch_id)
        print(job.id, job.status, job.errors)
        for file_id in (job.output_file_id, job.error_file_id):
            if file_id:
                for line in client.files.content(file_id).text.splitlines():
                    row = json.loads(line)
                    body = (row.get("response") or {}).get("body") or {}
                    answer = " ".join(
                        part["text"]
                        for item in body.get("output", [])
                        for part in item.get("content", [])
                        if part.get("type") == "output_text"
                    )
                    event = dict(enumerate(EVENTS)).get(int(row["custom_id"].split("-")[-1]), "?")
                    print(
                        row["custom_id"],
                        event,
                        row.get("error") or body.get("error") or answer or row,
                    )
        return
    upload = client.files.create(file=("pods.jsonl", payload.encode()), purpose="batch")
    job = client.batches.create(input_file_id=upload.id, endpoint=ENDPOINT, completion_window="24h")
    print("Check with: uv run main.py --status", job.id)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--submit", action="store_true")
    group.add_argument("--status", metavar="BATCH_ID")
    args = parser.parse_args()
    data = "".join(json.dumps(row) + "\n" for row in build(os.getenv("OPENAI_MODEL", "gpt-6-luna")))
    if args.submit or args.status:
        from openai import OpenAI

        run(OpenAI(), data, args.status)
    else:
        print(data, end="")
