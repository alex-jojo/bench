"""Send prebuilt model requests to a local inference endpoint; save raw responses."""
import argparse
import json
import random
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def infer(job, endpoint, out):
    dest = out / job["condition"] / job["instance"] / (job["id"] + ".json")
    if dest.exists():
        return
    payload = job["request"]
    request = Request(endpoint + "/chat/completions", data=json.dumps(payload).encode(),
                      headers={"Content-Type": "application/json"})
    for attempt in range(3):
        try:
            with urlopen(request, timeout=1200) as response:
                raw = json.load(response)
            break
        except (URLError, TimeoutError, ConnectionError) as exc:
            if attempt == 2 or isinstance(exc, HTTPError) and exc.code < 500 and exc.code != 429:
                raise
            time.sleep(2**attempt)
    assert raw["model"] == payload["model"] and len(raw["choices"]) == 1
    dest.parent.mkdir(parents=True, exist_ok=True)
    temp = dest.with_suffix(".tmp")
    temp.write_text(json.dumps(raw) + "\n")
    temp.replace(dest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--endpoint", required=True)
    parser.add_argument("--requests", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    jobs = [json.loads(line) for line in args.requests.read_text().splitlines()]
    random.Random(20261124).shuffle(jobs)
    with ThreadPoolExecutor(max_workers=16) as pool:
        futures = [pool.submit(infer, j, args.endpoint, args.out) for j in jobs]
        for n, f in enumerate(as_completed(futures), 1):
            f.result()
            if n % 12 == 0:
                print(f"{n}/{len(jobs)}", flush=True)
