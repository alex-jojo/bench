# Offline SkillRefiner for mail and checkout

Each instance has 20 synthetic historical submissions with binary feedback and 12 separate test cases. The `skillrefiner` condition freezes a skill for each instance and reuses it for all 12 cases. `seed_only` evaluates the same initial public skill.

## Runtime

Clone [OpenHands/SkillRefiner](https://github.com/OpenHands/SkillRefiner) at `5d595de4eca6451cece5251327cf23fb8c1de5be` and install its locked dependencies for Python 3.13. The benchmark uses its own Python interpreter to grade answers, record requests and supply the local embedding model. Set `BENCH_SKILLREFINER_RUNTIME` to a JSON file such as the following.

```json
{
  "upstream": "/path/to/clean/SkillRefiner",
  "python": "/path/to/worker/bin/python3.13",
  "packages": "/path/to/locked/packages",
  "cache_dir": "/path/to/writable/cache",
  "embedding_base_url": "benchmark-local",
  "embedding_model": "Qwen/Qwen3-Embedding-0.6B"
}
```

Omit `packages` if the worker environment already contains the locked dependencies. The local encoder runs on CPU. An OpenAI-compatible embeddings endpoint and its model name can be supplied in place of the local encoder. Upstream uses a 4B embedding model by default.

## Run

Run these commands from the repository root. Configure the existing benchmark tokenizer, endpoint URLs and physical GPU identities in a site-specific copy of the mail configuration. Use absolute paths in a relocated configuration.

```sh
python -B -m skill_experiments prepare --config skill_experiments/configs/mail_mixed.json --conditions skillrefiner --out results/mail_sr_prepare
python -B -m skill_experiments run --config /path/to/mail.local.json --conditions skillrefiner --out results/mail_sr
python -B -m skill_experiments audit --config /path/to/mail.local.json --out results/mail_sr
python -B -m order_checkout_env.run_skillrefiner prepare --instances OD01 --out results/order_sr_prepare
python -B -m order_checkout_env.run_skillrefiner build --instances OD01 --gpu 4 --out results/order_sr
python -B -m order_checkout_env.run_mail_style --store OD01 --condition skillrefiner --source results/order_sr --gpu 4 --out results/order_sr_test
```

Use distinct output directories for each independent shard. For mail, `--instances MX01` selects a shard. Without a selector the default mail suite covers MX01 through MX12. For the installed-worker and scorer regression tests, run `BENCH_TEST_SKILLREFINER=1 python -B -m unittest skill_experiments.test_skillrefiner`.

## Interpretation

Protocol `synthetic_binary_feedback_v4` uses upstream's polarity partition, summary embeddings, UMAP/HDBSCAN, proposal generation and merge loop. The adapter asks for concrete input facts from a one-step submission with binary feedback. If the model emits structured observations, the adapter serializes them as JSON strings for the upstream summarizer and embedding stage. The negative evidence gate sees all public training observations, submissions and outcomes for the same instance. A negative proposal needs an explicit JSON boolean true. Malformed or incomplete gate responses drop the candidate. Only refinement prompts include Qwen's soft `/no_think` instruction. Test prompts and sampling use the configured benchmark protocol.

During merge, the editor receives the upstream seed, candidates and conflict-resolution instructions. It writes the revised skill directly as Markdown. The bridge validates the document and serializes it into the upstream `proposed_content` field. This avoids nested JSON escaping and distinguishes skill editing from answering the task described inside the seed. The recorded response preserves the editor's original output.

Raw completions, finish reasons and token counts are recorded for each call. An incomplete intermediate completion is returned to its stage so independent candidates can still proceed. If no candidate survives, or the final merge fails, the instance has no frozen skill. The mail CLI exits with status 2 for partial coverage. Check `tested`, `planned` and `skipped_tests` in `AGGREGATE.json`, alongside `AUDIT.json`. The per-instance `refinement/FROZEN.json` records the protocol, upstream revision, embedding model, initial inputs and final content hashes.
