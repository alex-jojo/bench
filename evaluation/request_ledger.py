"""Durable transport-attempt records for the shared model evaluator."""
import json
from pathlib import Path
from tempfile import NamedTemporaryFile
import time
from urllib.error import HTTPError, URLError
from uuid import uuid4

from skill_experiments.model import save


def retryable(error):
    if isinstance(error, HTTPError):
        return error.code == 429 or error.code >= 500
    if isinstance(error, (URLError, TimeoutError, ConnectionError)):
        return True
    from openai import APIConnectionError, APIStatusError
    if isinstance(error, APIConnectionError):
        return True
    if isinstance(error, APIStatusError):
        hint = error.response.headers.get("x-should-retry")
        if hint in ("true", "false"):
            return hint == "true"
        return error.status_code in (408, 409, 429) or error.status_code >= 500
    return False


def send_request(folder, stage, max_tokens, send, *, attempts):
    request_id = uuid4().hex
    directory = folder / "http_attempts"
    directory.mkdir(parents=True, exist_ok=True)
    for number in range(1, attempts + 1):
        row = {"stage": stage, "request_id": request_id, "attempt": number,
               "max_tokens": max_tokens, "status": "started"}
        # Reserve a short unique name even if concurrent workers share a cached turn.
        with NamedTemporaryFile(dir=directory, prefix="", suffix=".json", mode="w", delete=False) as entry:
            json.dump(row, entry)
            path = Path(entry.name)
        try:
            response = send()
        except Exception as error:
            save(path, {**row, "status": "error", "error_type": type(error).__name__,
                        "status_code": getattr(error, "status_code", getattr(error, "code", None))})
            if number == attempts or not retryable(error):
                raise
            time.sleep(2 ** (number - 1))
        else:
            save(path, {**row, "status": "response_received"})
            return response


def request_counts(root):
    turns = set()
    requests = retries = 0
    for path in Path(root).rglob("http_attempts/*.json"):
        row = json.loads(path.read_bytes())
        turns.add(path.parent.parent)
        requests += 1
        retries += row["attempt"] > 1
    return {"logical_model_calls": len(turns), "physical_api_requests": requests, "automatic_retries": retries}
