# Qwen3-4B held-out evaluations, December 27–28, 2026

Qwen3-4B answered **12,420 of 39,192** scored cases correctly across 27 batches. All planned cases received a grade. Each row in the [case results](case-results.csv) links a score to its episode. The [instance results](instance-results.csv) list all 3,266 evaluated skill instances, and the [summary](summary.json) records the settings and batch totals.

## Coverage

| Group | Instances | Correct | Scored | Planned | Accuracy | Cases with format errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-4B writer](4b/README.md) | 1,067 | 3,105 | 12,804 | 12,804 | 24.25% | 1,488 |
| [Qwen3-8B writer](8b/README.md) | 471 | 1,440 | 5,652 | 5,652 | 25.48% | 858 |
| [Qwen3-14B writer](14b/README.md) | 1,728 | 7,875 | 20,736 | 20,736 | 37.98% | 1,786 |
| **All attempts** | 3,266 | 12,420 | 39,192 | 39,192 | 31.69% | 4,132 |

The three writers cover different sets of tasks. The Qwen3-8B column contains the additional evaluations from this round. Six of its methods cover only the twelve Floor Plan instances. Compare writers on matching method, family, instance and case IDs. The pooled accuracy weights each scored attempt equally.

## Browse episodes by method

Each link gives the correct and scored counts for that writer. The method pages link to individual instance reports.

| Method | Qwen3-4B writer | Qwen3-8B writer | Qwen3-14B writer |
| --- | ---: | ---: | ---: |
| Qwen One | [582 / 2,304](4b/qwen_one/README.md) | [59 / 144](8b/qwen_one/README.md) | [941 / 2,304](14b/qwen_one/README.md) |
| Qwen Twenty | [569 / 2,304](4b/qwen_twenty/README.md) | [38 / 144](8b/qwen_twenty/README.md) | [911 / 2,304](14b/qwen_twenty/README.md) |
| Qwen Merge20 | [597 / 2,304](4b/qwen_merge20/README.md) | [52 / 144](8b/qwen_merge20/README.md) | [959 / 2,304](14b/qwen_merge20/README.md) |
| Top-5 retrieval | [631 / 2,304](4b/bge_top5/README.md) | [43 / 144](8b/bge_top5/README.md) | [869 / 2,304](14b/bge_top5/README.md) |
| SkillPyramid | [103 / 432](4b/skillpyramid/README.md) | [31 / 144](8b/skillpyramid/README.md) | [755 / 2,304](14b/skillpyramid/README.md) |
| SkillOpt v4 | [31 / 144](4b/skillopt/README.md) | [38 / 144](8b/skillopt/README.md) | [841 / 2,304](14b/skillopt/README.md) |
| SkillRefiner v5 | [70 / 420](4b/skillrefiner/README.md) | [681 / 2,304](8b/skillrefiner/README.md) | [909 / 2,304](14b/skillrefiner/README.md) |
| Trace2Skill | [429 / 2,304](4b/trace2skill/README.md) | [446 / 2,304](8b/trace2skill/README.md) | [544 / 2,304](14b/trace2skill/README.md) |
| SkillState L2 | [93 / 288](4b/skill_state/README.md) | [52 / 180](8b/skill_state/README.md) | [1,146 / 2,304](14b/skill_state/README.md) |

## Reading the records

The solver used temperature 0, thinking enabled, a 32,768-token context window and a maximum of 8,192 generated tokens per turn. Grading feedback was hidden. Multi-select used interactive legal-action decoding. The OL runs used the v1 `add_section` profile.

- Each `episode.json` contains the initial messages, ordered public steps and final grade. A [multi-select example](14b/qwen_one/multi_select/PR01/cases/Q01/episode.json) also has a [native trajectory](14b/qwen_one/multi_select/PR01/cases/Q01/trajectory.json). The 9,276 native trajectories describe the same interactions as their corresponding episodes. Count each episode once.
- Each `metrics.json` records the protocol, settings, case IDs, frozen skill hashes, grades and model calls. CSV file paths are relative to this directory. The key for a scored attempt is writer, method, family, instance and case.
- The release omits private answer keys, author-only transitions, server endpoints and raw inference logs. It retains incorrect answers, invalid submissions and truncated replies.
- The [Qwen3-4B inputs](https://github.com/alex-jojo/bench/tree/03bc7906e900646161766754761deae46ebb3dcb/skills/4b%20skill) and [Qwen3-8B and Qwen3-14B inputs](https://github.com/alex-jojo/bench/tree/00a9d513e5af8421e77482a0466a1bdcafb6f769/skills) are pinned to their evaluation revisions. Continuations include prior completed instances once. Each method summary identifies the source run of every instance.

## Format errors and length limits

The evaluator counted 10,699 turns with formatting errors across 4,132 cases. Of those cases, 581 ultimately succeeded and 3,551 failed. A multi-turn task can recover from a rejected action. The [scoring guide](../../README.md) explains the native checks.

In 3,977 cases, at least one turn with a format error reached 8,192 generated tokens. In 3,900 cases, at least one such turn had no final answer. The case CSV records the number of these capped turns in `capped_error_turns` and flags an empty final answer on any such turn with `empty_capped_error`. These observations do not establish how the scores would change with a larger budget.

Four SkillRefiner v5 instances had partial refinement formats. Their `refinement_format_status` appears separately in the instance CSV. All four have complete evaluation coverage.

## Verify the files

Run `sha256sum -c SHA256SUMS` from this directory to check the indexes and the 27 method manifests. Run the same command inside a writer’s method directory to verify its reports and trajectories.
