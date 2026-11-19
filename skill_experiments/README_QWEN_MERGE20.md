# Merge twenty Qwen skills in one call

`qwen_merge20` validates the twenty individual final skills, sorts them by source ID and sends their full text, the instance ID and `qwen_merge20_prompt.txt` to Qwen3-4B. The request, raw response, native reasoning and final body are recorded. The first complete response becomes `SKILL.md` for all tests of that instance. Mail uses current test12 grading. Mail, Puzzle and supplier review use the shared evaluator. Workflow uses its multistep evaluator and process scores.

## Run

Run from the repository root with the configured Python interpreter. By default, mail tests all 144 emails and the other suites test their first instance. Use `--endpoint-config endpoint.json` for a different service with `base_url`, `gpu_index` and `gpu_uuid`.

```bash
# Run from the repository root
PY=python

"$PY" -u -B -m skill_experiments.qwen_merge20 mail_mixed
"$PY" -u -B -m skill_experiments.qwen_merge20 puzzle
"$PY" -u -B -m skill_experiments.qwen_merge20 pr01_suite
"$PY" -u -B -m skill_experiments.qwen_merge20 workflow_dependency
```

Run all mail instances followed by the first instance of each of the three other environments:

```bash
"$PY" -u -B -m skill_experiments.qwen_merge20 all
```

Mail uses the 240 matching seeds under `storage/skill_pyramid/mail_core12_english_v1/prepared`. Override with `--mail-prepared`. Select all other ready instances with `--all-ready`. `--check-only` checks hashes, budgets, tests and service health. `--offline-check` uses the local tokenizer and skips the connection.

The foreground command reports instance, merge call, question, step and result, updating wait time every 15 seconds. Each run writes a new directory under `results/` with progress and results JSON, the source-skill list, frozen skill, call ledger and per-question artifacts.

The original GPU 8 endpoint was `127.0.0.1:18008`. Settings are 32,768 context tokens, 16,384 merge tokens, 4,096 test tokens, thinking enabled, temperature 0.6, top-p 0.95 and top-k 20. Incomplete merges and over-budget initial tests skip the instance with an audit record. Network or runtime failure stops the batch.
