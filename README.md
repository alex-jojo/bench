# Bench

Bench evaluates how well an agent can learn an instance's rules from past trajectories and apply them to held-out cases. Run all new held-out model evaluations with `python -m skill_experiments eval FAMILY INSTANCE METHOD`. Each environment supplies its own data, model interface and grader.

| Directory | What's inside |
| --- | --- |
| [`tasks/`](tasks/README.md) | Training evidence, held-out cases, execution protocols and graders for [Boolean classification](tasks/boolean/README.md), [multi-select](tasks/multi_select/README.md), [dependency](tasks/dependency/README.md) and [state prediction](tasks/state_prediction/README.md). |
| [`baselines/`](baselines/README.md) | The ten comparison conditions, the inputs each can see and the implementations that produce skills. |
| [`skills/`](skills/README.md) | Published frozen collections by family and instance, with file paths, SHA-256 records and storage requirements. |
| [`evaluation/`](evaluation/README.md) | The shared solver, native grading adapters and replay code behind `python -m skill_experiments eval FAMILY INSTANCE METHOD`. |
| [`experiments/`](experiments/README.md) and [`evaluation/verification/`](evaluation/verification/) | Skill generation, evaluation adapters and offline release checks. |
| [Release notes](tasks/EDITIONS.md) and [archive index](archives/README.md) | Dataset editions, historical variants and reproduction instructions. |
| [`storage/`](storage/) | Shared datasets and mount points for model weights and external skill collections. |

The [PR01 walkthrough](#supplier-review-walkthrough-pr01) follows one procurement organization from its public training data to the score for each held-out application.

## Supplier review walkthrough (PR01)

PR01 represents one procurement organization. Each test case asks the agent to inspect a supplier's documents and submit its review under that organization's policy. Run the commands from the repository root with Python 3.10 or later. See [local setup](#run-locally) for checkout requirements.

**1. Inspect the data.** The instance ships [20 public training trajectories](storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/instances/PR01/public/training/trajectories.jsonl), [12 held-out questions](storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/instances/PR01/public/test/questions.jsonl) and a [tool catalog](storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data/instances/PR01/public/tools.json). These commands validate the inputs on CPU and show the opening messages for the first test case.

```sh
python -m skill_experiments.family_skills multi_select PR01 check
python -m multi_select messages PR01 Q01 --protocol interactive
```

**2. Generate one skill for PR01.** The `qwen_one` method gives Qwen all 20 public training trajectories in one prompt. For a model run, copy the [example configuration](experiments/skill_experiments/configs/pr01_af_twelve.example.json) to `pr01.local.json` in the same directory. Set `endpoints.extraction` to an object containing your extraction service's `base_url`, `gpu_index` and `gpu_uuid`, and point `tokenizer` at the matching local weights. The [runtime guide](experiments/qwen3_runtime/ENVIRONMENT.md) describes the extraction service.

```sh
run=runs/multi_select/PR01/interactive/qwen_one
python -m skill_experiments.family_skills multi_select PR01 extract --method qwen_one \
  --config experiments/skill_experiments/configs/pr01.local.json --out "$run/skill"
```

Extraction writes `skill/SKILL.md` and its SHA-256 digest in `skill/FROZEN.json` below `$run`.

**3. Evaluate the frozen skill.** Set `OPENAI_COMPATIBLE_BASE_URL` to the solving model's vLLM API root ending in `/v1`. For Qwen3-4B, the [interactive runner](experiments/README.md#multi-turn-tool-use) allows free reasoning and then constrains the tool call to the public action grammar. Supply the matching local tokenizer with `--tokenizer` or place it under `storage/models/Qwen3-4B`. The following command reuses the skill for all 12 cases. Each case starts a new tool session, and the grader records step rewards privately.

```sh
python -m skill_experiments eval multi_select PR01 qwen_one --protocol interactive \
  --skill-file "$run/skill/SKILL.md" --out "$run/eval"
```

Open `$run/eval/metrics.json` for the number correct (`correct`), the number scored (`total`) and the number requested (`planned`). Its `skill_sha256_by_case` entries identify the skill used on each case. Open `$run/eval/cases/Q01/episode.json` for the first case's opening messages, actions, observations and final grade. See the [supplier review scoring rules](tasks/multi_select/supplier-review/source/suite.py) and [shared evaluator](evaluation/baseline_eval.py) for how these results are produced.

## Run locally

Use Python 3.10 or later and a checkout with Git symbolic links enabled. On Linux and macOS this is the normal checkout mode. On Windows, WSL on its Linux filesystem is one option. Install the checkout in your Python environment to expose the benchmark modules at their published import names. Initialize the two pinned dependencies for methods that use them.

```sh
python -m pip install -e .
git submodule update --init -- baselines/upstream/Trace2Skill baselines/upstream/skill_pyramid
python -B -m email_classification_env instances
python -B -m order_checkout_env show --instance OD01 --case Q01 --condition direct
python -B tasks/boolean/code-review-routing/source/episode.py prompt CO01 Q01 --balanced --condition direct
python -B -m hotel_booking_env messages HT01 Q01
python -B -m multi_select messages GB01 Q01
python -B -m multi_select messages OL01 Q01 --condition given_rules
python -B -m report_refresh_env show --mode grouped --instance R01 --case T01 --condition given_rules
```

## Verify the shipped tasks

The fixture checks use local data and make no model calls. The isolation check repeats them while monitoring file access to retired inputs.

```sh
python -B evaluation/verification/verify_release.py --fixtures-only --out results/fixtures.json
python -B evaluation/verification/verify_isolation.py --fixtures-only --out results/isolation.json
```

The [dataset notes](tasks/EDITIONS.md) identify variants, the version-matched Workflow backend and the frozen skills used for model evaluations. See the [shared pipeline tests](experiments/skill_experiments/TESTING.md) for additional regression coverage.

## Model evaluations

For instance-wide skills, pass `--skill-file` to the shared evaluator. For `bge_top5` and `skillpyramid`, pass `--case-skills` pointing to a directory containing `<case>/TASK_SKILL.md` for each case. New SkillRefiner jobs use the [v5 launcher](experiments/skillrefiner_v5/README.md). Report the receipt's `refinement_format_status` separately from scoring coverage. SkillRefiner scoring verifies the frozen skill, official proposal, v5 run and receipt, stage counts, and the archived inputs against the selected training profile before inference. Pass the selected attempt's `SKILL.md` to the CLI, or supply its directory as `refinement_dir` to `evaluate()`.

The shared evaluator reports `logical_model_calls` for turns that dispatch a request, `physical_api_requests` for HTTP attempts including retries, and `automatic_retries` for repeat attempts. Each turn's `http_attempts/` records the stage, token cap and outcome. A terminal transport failure preserves the attempt records under a sibling `<destination>.failed-*` directory. Skill generation defaults to 16,384 output tokens per call. Held-out evaluation in all four families defaults to 8,192 output tokens per turn, including reasoning and the final answer or action. Use `--test-tokens` to override the turn budget. Interactive Qwen3-4B Multi-Select runs record `multi-select-legal-action-v1` in `answer_protocol` and send two requests per turn before retries. Other runs use `single-chat-thinking-v1`. The evaluator stores each turn's requests and responses under `cases/<case>/turn-<number>/`.

The skill extraction pipeline stores public evidence in `provenance/data`. Its manifest records SHA256 digests for the complete evaluator dataset and runtime sources, including author-only mechanism configurations. Run `audit` with the matching dataset in the config to replay grading. Oracle contexts, raw model messages and graded transcripts can contain hidden rules or outcomes and require separate review before publication.

Mount local Qwen weights at `storage/models/Qwen3-4B/`. Install the dependencies for the chosen method and configure its endpoint URL, physical GPU index and GPU UUID. Relative paths in a configuration resolve against the configuration file. CLI paths resolve against the working directory. Use a fresh output directory for each run. Shell wrappers use `BENCH_PYTHON`, then `.venv/bin/python`, then Python on `PATH`.

- [Shared evaluation examples for the four families](experiments/README.md)
- [Qwen runtime](experiments/qwen3_runtime/ENVIRONMENT.md)
- [Shared experiments and Trace2Skill](experiments/skill_experiments/README.md)
- [Pinned upstream versions](baselines/UPSTREAM.md)
- [Offline SkillRefiner for email, checkout, puzzle, workshop and supplier review](baselines/SKILLREFINER.md)

## Editions and authoring

Use English for new questions, prompts, options, training histories, policies, answer keys and documentation. BR01 business lookup is [archived](archives/2026-11-20_br01_business_lookup/README.md). The original six-environment publication is available under the [english-20261115 tag](https://github.com/alex-jojo/bench/tree/english-20261115/releases/english_20261115).
