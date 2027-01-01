# Held-out evaluation

## Qwen3-4B self-evaluation

The [December 30 results](trajectories/qwen3-4b-20261230/README.md) add 7,932 graded cases for 661 Qwen3-4B skills. Qwen3-4B answered 1,891 correctly at temperature 0. Together with the December 28 release, this covers all 1,728 Qwen3-4B skill instances across nine methods, with 4,996 correct answers in 20,736 attempts.

[Compare all nine methods](trajectories/qwen3-4b-20261230/combined-method-results.csv) or browse the new [instance reports](trajectories/qwen3-4b-20261230/instance-results.csv) and [case trajectories](trajectories/qwen3-4b-20261230/case-results.csv).

## Direct with Qwen3-4B

The [December 18 Direct control](trajectories/direct/9b71af2c7d/README.md) scored **196 of 2,304 held-out cases (8.51%)** at temperature 0 without instance rules or generated skills. Browse the [16 environments](trajectories/direct/9b71af2c7d/environment-results.csv) and [192 instance reports](trajectories/direct/9b71af2c7d/instance-results.csv). The [case index](trajectories/direct/9b71af2c7d/case-results.csv) gives the score and trajectory paths for each attempt.

## Direct20 with Qwen3-4B

The [December 31 Direct20 evaluation](trajectories/direct20/d20b4cb12ab/README.md) scored **481 of 2,304 held-out cases (20.88%)** at temperature 0. Qwen3-4B received 20 training histories per instance. Browse the [16 environments](trajectories/direct20/d20b4cb12ab/environment-results.csv), [192 instance reports](trajectories/direct20/d20b4cb12ab/instance-results.csv) and [case results with trajectory paths](trajectories/direct20/d20b4cb12ab/case-results.csv).

## Given Rules with Qwen3-4B

On December 30, 2026, Qwen3-4B solved **2,208 of 2,304 held-out cases (95.83%)** at temperature 0 with the instance rules supplied directly. The [Given Rules report](trajectories/given_rules/gr4b1230c71d/README.md) covers all 16 environments and links to the 192 instance reports. Download the [environment results](trajectories/given_rules/gr4b1230c71d/environment-results.csv) or the [case results](trajectories/given_rules/gr4b1230c71d/case-results.csv) to compare scores.

## December 2026 Qwen3-4B evaluations

[Browse all 27 batches](trajectories/qwen3-4b-20261228/README.md) or download the [case results](trajectories/qwen3-4b-20261228/case-results.csv) and [instance results](trajectories/qwen3-4b-20261228/instance-results.csv). Qwen3-4B answered 12,420 of 39,192 scored cases correctly. The release includes the public episodes for every attempt and the native trajectories for 9,276 multi-select cases.

| Skill writer | Correct | Scored | Planned |
| --- | ---: | ---: | ---: |
| [Qwen3-4B](trajectories/qwen3-4b-20261228/4b/README.md) | 3,105 | 12,804 | 12,804 |
| [Qwen3-8B](trajectories/qwen3-4b-20261228/8b/README.md) | 1,440 | 5,652 | 5,652 |
| [Qwen3-14B](trajectories/qwen3-4b-20261228/14b/README.md) | 7,875 | 20,736 | 20,736 |

Coverage varies by writer and method. The Qwen3-8B results above include only the cases evaluated in this round.

## Earlier evaluations

The earlier scores below refer to their original frozen inputs. They predate the Floor Plan update with process feedback. For replay use the linked revisions and recorded hashes. See [historical skills](../archives/skills/README.md) and [current coverage](../skills/README.md).

Browse [all 2,268 SkillState L2 held-out trajectories](trajectories/skill_state/4ccf18cfdf/README.md) from the December 17, 2026 run. Qwen3-4B answered 889 cases correctly across 189 instances (39.20%).

### Qwen3-8B skill evaluations

Qwen3-4B evaluated four methods on the same 2,304 held-out cases at temperature 0 with `--feedback hidden`. See [Dependency observations](#dependency-observations) for the behavior of this flag in archived runs. Each method covers 192 instances in 16 environments. The results include all attempts, including format errors.

| Method | Correct | Scored | Planned | Accuracy | Results |
| --- | ---: | ---: | ---: | ---: | --- |
| [Qwen One](trajectories/qwen_one/Ysn8D8XZ/README.md) | 650 | 2,304 | 2,304 | 28.21% | [Summary](trajectories/qwen_one/Ysn8D8XZ/summary.json) |
| [Qwen Twenty](trajectories/qwen_twenty/uzBBTsgQ/README.md) | 748 | 2,304 | 2,304 | 32.47% | [Summary](trajectories/qwen_twenty/uzBBTsgQ/summary.json) |
| [Qwen Merge20](trajectories/qwen_merge20/uzBBTsgQ/README.md) | 686 | 2,304 | 2,304 | 29.77% | [Summary](trajectories/qwen_merge20/uzBBTsgQ/summary.json) |
| [SkillPyramid](trajectories/skillpyramid/uzBBTsgQ/README.md) | 662 | 2,304 | 2,304 | 28.73% | [Summary](trajectories/skillpyramid/uzBBTsgQ/summary.json) |

Download [all 9,216 case results](trajectories/qwen3-8b-case-results.csv). Each row identifies the method, task family, instance and case, with a binary correctness score, model call count, format error count and episode path relative to the CSV. A multi-select native trajectory describes the same case as its episode.

## Run an evaluation

For rule-based reviews of skill text, see the [skill fidelity prompt and reproducible Sol/Astra inputs](skill_fidelity/README.md). Browse scores and supporting evidence for nine methods with [Qwen3-8B](skill_fidelity/results/qwen3-8b/README.md) and [Qwen3-14B](skill_fidelity/results/qwen3-14b/README.md).

Use this evaluator for every new held-out model run. Run from the repository root with `python -m skill_experiments eval FAMILY INSTANCE METHOD --out DIRECTORY`. Use a fresh directory for each run. The [task catalog](../tasks/README.md) identifies the dataset, protocol and native grader for each environment. The [baseline guide](../baselines/README.md) lists valid methods, required skill files and endpoint settings.

| Module | Responsibility |
| --- | --- |
| [baseline_eval.py](baseline_eval.py) | Load the instance-wide or per-case skill, run the solver, record transcripts and aggregate grades. |
| [baseline_suites.py](baseline_suites.py) | Resolve the family and instance to their released questions, public messages, environment session and grader. |
| [baseline_replay.py](baseline_replay.py) | Replay recorded model replies against the same environment and check the original grades. |

Each scored case has a `cases/<case>/episode.json`. The run's `metrics.json` records the selected cases, model settings, per-case skill digests, correct answers, scored cases and planned cases. An unscored case is identified separately. SkillRefiner also records `refinement_format_status` from its v5 receipt.

Multi-select uses interactive tool episodes with hidden step rewards by default. All Qwen3-4B methods use [legal-action decoding](../tasks/multi_select/suite/README.md#interactive-test-trajectories) for these episodes. The evaluator requires the matching local tokenizer and records `answer_protocol=multi-select-legal-action-v1`. Use the original protocol for an archived replay. See the [PR01 walkthrough](../README.md#supplier-review-walkthrough-pr01) for a complete example and [verification](verification/) for the offline checks.

Runs with `format_errors_version` set to `native_submission_v1` count one format error for each scored turn with an incomplete reply or a submission rejected by the native format checks. These include invalid labels or state shapes, unknown tools, invalid arguments and malformed supplier reports. A well-formed wrong prediction, a premature submission with a valid payload, or a valid operation attempted before its prerequisites earns zero format errors. The run total sums the per-case counts. Replay uses the original counting rule for older runs that omit the version.

### Dependency observations

New dependency evaluations record `"observation_protocol": "dependency-hidden-v1"` in `metrics.json`. The solver receives the operation status, updated state, remaining resources and any format errors. The evaluator removes `process_score` from each live observation before the next model call. Training histories, including the examples supplied by Direct20, retain their rewards. The native receipts in `episode.json` and the final grades retain the original scoring data.

Before this version, Workshop, Grouped Ledger and Component Upgrade sent cumulative progress to the solver even with `--feedback hidden`. Floor Plan already hid progress. Replay preserves the original observations for unversioned runs. Keep the affected historical results separate from new evaluations.
