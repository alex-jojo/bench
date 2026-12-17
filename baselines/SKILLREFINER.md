# Offline SkillRefiner for mail and checkout

Each instance has 20 synthetic historical submissions with binary feedback and 12 separate test cases. The `skillrefiner` condition freezes a skill for each instance and reuses it for all 12 cases.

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
python -B -m skill_experiments prepare --config experiments/skill_experiments/configs/mail_mixed.json --conditions skillrefiner --out results/mail_sr_prepare
python -B -m skill_experiments run --config /path/to/mail.local.json --conditions skillrefiner --out results/mail_sr
python -B -m skill_experiments audit --config /path/to/mail.local.json --out results/mail_sr
python -B -m order_checkout_env.run_skillrefiner prepare --instances OD01 --out results/order_sr_prepare
python -B -m order_checkout_env.run_skillrefiner build --instances OD01 --gpu 4 --out results/order_sr
python -m skill_experiments eval boolean OD01 skillrefiner --skill-file results/order_sr/instances/OD01/SKILL.md --out results/order_sr_test
```

Use distinct output directories for each independent shard. For mail, `--instances MX01` selects a shard. Without a selector the default mail suite covers MX01 through MX12. For the installed-worker and scorer regression tests, run `BENCH_TEST_SKILLREFINER=1 python -B -m unittest skill_experiments.test_skillrefiner`.

## Refinement prompts

New extractions in this checkout use [instance_rules_v2](../experiments/skill_experiments/skillrefiner_prompts.py).
The merge shows the seed as Markdown and gives a valid JSON example with a single escaped Markdown
string in `proposed_content`. Set `"refinement_prompt": "instance_rules_v1"` for the earlier merge wording.
The single-history summary stays on `qwen_twenty_evidence_v1`. Embeddings, positive and negative
partitions, clustering, negative-only verification, JSON fields and the v5 format protocol stay unchanged.

* Cluster proposals distinguish observed constraints from explanations of an episode's outcome.
  Negative proposals can preserve valid observations. Their audit checks the claimed constraint
  against the cluster summaries even when the cause of failure is unknown.
* The final merge checks proposed rules against the observations in every available summary, including
  histories outside the retained clusters. A summary with no observations is marked as summary-only.
  The model must give explicit decisions, resolve conflicts and identify unresolved branches.
  Information lost during summarization may still be missing. No extra model call or raw history is added.

Both `run.json` and `FROZEN.json` record `refinement_prompt` and, for the new prompts, `refinement_family`.
Use `"refinement_prompt": "upstream"` in the runtime JSON to reproduce the original cluster and merge
prompts. Existing receipts without that field retain their original meaning. Keep the profiles in separate
result directories. Stage the whole checkout including the prompt module and use its v5 installer.

## Interpretation

New runs use `upstream_skillrefiner_cluster_format_v5` with the pinned upstream stages and the public learning context of the single-trajectory Qwen baseline. The benchmark checks the completed answer for each summary, cluster proposal, negative proposal audit and final merge. It can recover literal layout characters inside JSON strings and one surplus closing delimiter after a complete object. For proposals and audits it can also recover an invalid escape before an apostrophe or a complete object repeated twice with identical field values. Conflicting objects are rejected. These checks use the original model call.

Each instance's `JSON_FORMAT.json` records valid, repaired and rejected responses by stage. Each entry identifies its call. Cluster entries include the partition polarity, cluster ID and member trace IDs. A rejected proposal is skipped. An unreadable audit retains the proposal under upstream's fail-open policy and records `proposal_kept_unverified`. A valid audit records its boolean verdict. A rejected summary is skipped before clustering, and a rejected merge fails extraction.

For a frozen skill, `FROZEN.json` includes the stage counts and a `format_status` of `partial` if any response was rejected, or `complete` otherwise. The evaluation reports scoring coverage separately and identifies scored instances with partial refinement. Frozen skills match upstream's `official/combined/proposed_skill.md` byte for byte. Archived v4 runs recorded only summaries and merges. Their receipts and scores retain their original meaning.

Use v5 for every new extraction and scored run. The Boolean, state prediction, dependency and interactive GB/PR/MR launchers report `skillrefiner_protocol` and `refinement_format_status` per scored instance. Their run summaries list `partial_format_instances` separately from failed or unscored cases. Use the [v5 installer](../experiments/skillrefiner_v5/README.md) to prepare fresh standalone launchers or update a compatible older checkout.

Each new SkillRefiner run uses the same single-history induction messages as the selected environment and protocol's `qwen_twenty` baseline. It retains the public task instructions, evidence requirements and original user message. The requested output is a JSON object with a `summary` string and an `observations` array of strings. The run records `qwen_twenty_evidence_v1` in `run.json` and `FROZEN.json` and hashes the exact messages in `inputs/summary_prompts.json`.

Model choices and token limits are benchmark settings. For the balanced English mail run these are Qwen3-4B with thinking enabled, Qwen3-Embedding-0.6B on CPU, an 8192-token refinement cap, and a 4096-token test cap. The per-instance inputs consist of synthetic demonstrations with binary correctness feedback.

When upstream returns no proposed skill, the run records an extraction failure and the number of skipped refined-skill tests. The mail CLI returns status 2 on partial coverage. See `AGGREGATE.json`, `AUDIT.json`, and the per-instance `refinement/FROZEN.json`.

Historical protocols named `synthetic_binary_feedback_v2` through `synthetic_binary_feedback_v4` used benchmark-specific refinement behavior. The 34/144 result at commit `4ba2443` belongs to v4 and includes two independent extraction reruns. Compare protocol identifiers when using archived results.

The opt-in integration test replays the same model responses and cached embedding vectors through a second, direct call to the upstream entry point. It compares every outgoing model message, the summary files, candidate and rejection records, and the final skill bytes.

## Puzzle, workshop and supplier histories

The shared runner converts the twenty public histories of each instance into trace spans and assigns the observed binary reward. Puzzle uses the board history, supplier review uses the application and tool observations, and workshop uses the execution backend paired with the published W01–W12 dataset. Each held-out question starts with a fresh session.

For Board, Tank, Queue Editor and Rail Junction, the baseline asks the model to infer action effects from observed state transitions. Earlier state runs used `state_transition_evidence_v1` and stored their messages in `inputs/state_summary_prompts.json`. The receipt verifier reconstructs each run's recorded prompt version. Each polarity goes through the upstream clustering, proposal and merge stages.

Use the runtime and embedding setup above. Configure the endpoints in the selected config and choose a fresh output directory for each invocation.

```sh
python -B -m skill_experiments run --config experiments/skill_experiments/configs/puzzle.json --instances P01 --conditions skillrefiner --out results/puzzle-refinement
python -B -m skill_experiments run --config experiments/skill_experiments/configs/workflow_skillrefiner.example.json --instances W01 --conditions skillrefiner --out results/workshop-refinement
python -B -m skill_experiments run --config experiments/skill_experiments/configs/pr01_af_twelve.example.json --instances PR01 --conditions skillrefiner --out results/supplier-refinement
```
