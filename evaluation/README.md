# Held-out evaluation

Browse [all 2,268 SkillState L2 held-out trajectories](trajectories/skill_state/4ccf18cfdf/README.md) from the December 17, 2026 run. Qwen3-4B answered 889 cases correctly across 189 instances (39.20%).

Browse [all 2,304 Qwen One held-out trajectories](trajectories/qwen_one/Ysn8D8XZ/README.md) from the December 17, 2026 evaluation of 192 Qwen3-8B skills with Qwen3-4B.

For rule-based reviews of skill text, see the [skill fidelity prompt and reproducible Sol/Astra inputs](skill_fidelity/README.md).

Use this evaluator for every new held-out model run. Run from the repository root with `python -m skill_experiments eval FAMILY INSTANCE METHOD --out DIRECTORY`. Use a fresh directory for each run. The [task catalog](../tasks/README.md) identifies the dataset, protocol and native grader for each environment. The [baseline guide](../baselines/README.md) lists valid methods, required skill files and endpoint settings.

| Module | Responsibility |
| --- | --- |
| [baseline_eval.py](baseline_eval.py) | Load the instance-wide or per-case skill, run the solver, record transcripts and aggregate grades. |
| [baseline_suites.py](baseline_suites.py) | Resolve the family and instance to their released questions, public messages, environment session and grader. |
| [baseline_replay.py](baseline_replay.py) | Replay recorded model replies against the same environment and check the original grades. |

Each scored case has a `cases/<case>/episode.json`. The run's `metrics.json` records the selected cases, model settings, per-case skill digests, correct answers, scored cases and planned cases. An unscored case is identified separately. SkillRefiner also records `refinement_format_status` from its v5 receipt.

Multi-select uses interactive tool episodes with hidden step rewards by default. All Qwen3-4B methods use [legal-action decoding](../tasks/multi_select/suite/README.md#interactive-test-trajectories) for these episodes. The evaluator requires the matching local tokenizer and records `answer_protocol=multi-select-legal-action-v1`. Use the original protocol for an archived replay. See the [PR01 walkthrough](../README.md#supplier-review-walkthrough-pr01) for a complete example and [verification](verification/) for the offline checks.

Runs with `format_errors_version` set to `native_submission_v1` count one format error for each scored turn with an incomplete reply or a submission rejected by the native format checks. These include invalid labels or state shapes, unknown tools, invalid arguments and malformed supplier reports. A well-formed wrong prediction, a premature submission with a valid payload, or a valid operation attempted before its prerequisites earns zero format errors. The run total sums the per-case counts. Replay uses the original counting rule for older runs that omit the version.
