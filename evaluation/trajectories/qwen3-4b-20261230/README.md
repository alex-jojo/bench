# Qwen3-4B self-evaluation · December 30, 2026

Qwen3-4B answered **1,891 of 7,932 cases correctly (23.84%)** using 661 [skills it wrote](https://github.com/alex-jojo/bench/tree/cecc9b839ed978c3bffa17aa0116c6ff2aabf109/skills/4b%20skill). Each instance has 12 graded cases. These four batches complete the [December 28 release](../qwen3-4b-20261228/4b/README.md) for this writer and solver.

Browse the [case results](case-results.csv), [instance results](instance-results.csv) and [batch summary](summary.json). The case and instance files cover only the new evaluations.

## New evaluations

| Group | Instances | Correct | Scored | Planned | Accuracy | Cases with format errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [SkillPyramid](4b/skillpyramid/README.md) | 156 | 441 | 1,872 | 1,872 | 23.56% | 134 |
| [SkillOpt v4](4b/skillopt/README.md) | 180 | 410 | 2,160 | 2,160 | 18.98% | 181 |
| [SkillRefiner v5](4b/skillrefiner/README.md) | 157 | 496 | 1,884 | 1,884 | 26.33% | 112 |
| [SkillState L2](4b/skill_state/README.md) | 168 | 544 | 2,016 | 2,016 | 26.98% | 390 |
| **Total** | 661 | 1,891 | 7,932 | 7,932 | 23.84% | 817 |

These methods had different sets of remaining instances. Use the combined table below to compare their results on the same tasks.

## All Qwen3-4B skills evaluated by Qwen3-4B

The [combined results](combined-method-results.csv) include each method, family, instance and case once. The two releases cover the same 192 instances per method when combined. Each score links to its release.

| Method | December 28 | December 30 | Combined | Accuracy |
| --- | ---: | ---: | ---: | ---: |
| Qwen One | [582 / 2,304](../qwen3-4b-20261228/4b/qwen_one/README.md) | — | 582 / 2,304 | 25.26% |
| Qwen Twenty | [569 / 2,304](../qwen3-4b-20261228/4b/qwen_twenty/README.md) | — | 569 / 2,304 | 24.70% |
| Qwen Merge20 | [597 / 2,304](../qwen3-4b-20261228/4b/qwen_merge20/README.md) | — | 597 / 2,304 | 25.91% |
| Top-5 retrieval | [631 / 2,304](../qwen3-4b-20261228/4b/bge_top5/README.md) | — | 631 / 2,304 | 27.39% |
| SkillPyramid | [103 / 432](../qwen3-4b-20261228/4b/skillpyramid/README.md) | [441 / 1,872](4b/skillpyramid/README.md) | 544 / 2,304 | 23.61% |
| SkillOpt v4 | [31 / 144](../qwen3-4b-20261228/4b/skillopt/README.md) | [410 / 2,160](4b/skillopt/README.md) | 441 / 2,304 | 19.14% |
| SkillRefiner v5 | [70 / 420](../qwen3-4b-20261228/4b/skillrefiner/README.md) | [496 / 1,884](4b/skillrefiner/README.md) | 566 / 2,304 | 24.57% |
| Trace2Skill | [429 / 2,304](../qwen3-4b-20261228/4b/trace2skill/README.md) | — | 429 / 2,304 | 18.62% |
| SkillState L2 | [93 / 288](../qwen3-4b-20261228/4b/skill_state/README.md) | [544 / 2,016](4b/skill_state/README.md) | 637 / 2,304 | 27.65% |
| **Total** | 3,105 / 12,804 | 1,891 / 7,932 | 4,996 / 20,736 | 24.09% |

The [Given Rules baseline](../given_rules/gr4b1230c71d/README.md) supplies the rules directly. Its 2,304 cases are separate from the skill totals.

## Evaluation protocol

The solver used temperature 0, thinking enabled, a 32,768-token context window and up to 8,192 output tokens per turn. Grading feedback was hidden. Multi-select used interactive legal-action decoding and per-request cache isolation. OL used the v1 `add_section` profile.

Each `episode.json` contains the opening messages, public steps and final grade. The 2,244 native multi-select trajectories describe the same interactions as their corresponding episodes. Count each case once. The instance reports record the frozen skill hashes, settings and grades. Private answer keys, author-only transitions, server endpoints and raw inference logs are excluded.

The evaluator recorded 1,755 format errors across 817 cases. Of these cases, 49 ultimately succeeded. All attempts are included in the score. The [scoring guide](../../README.md) describes the task protocols.

SkillRefiner v5 recorded 151 complete and 6 partial refinement formats. All 157 instances received 12 grades each. The instance CSV reports the format status separately.

## Integrity checks

Run `sha256sum -c SHA256SUMS` here to check the indexes and four method manifests. Run the same command in each method directory to check its reports and trajectories.
