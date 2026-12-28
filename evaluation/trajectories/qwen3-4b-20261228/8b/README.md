# Qwen3-4B evaluation of Qwen3-8B skills

This round evaluated the remaining skills. Six methods cover FP01–FP12 only. Trace2Skill and SkillRefiner cover all 192 instances each, and SkillState covers 15.

| Group | Instances | Correct | Scored | Planned | Accuracy | Cases with format errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen One](qwen_one/README.md) | 12 | 59 | 144 | 144 | 40.97% | 45 |
| [Qwen Twenty](qwen_twenty/README.md) | 12 | 38 | 144 | 144 | 26.39% | 90 |
| [Qwen Merge20](qwen_merge20/README.md) | 12 | 52 | 144 | 144 | 36.11% | 59 |
| [Top-5 retrieval](bge_top5/README.md) | 12 | 43 | 144 | 144 | 29.86% | 55 |
| [SkillPyramid](skillpyramid/README.md) | 12 | 31 | 144 | 144 | 21.53% | 56 |
| [SkillOpt v4](skillopt/README.md) | 12 | 38 | 144 | 144 | 26.39% | 48 |
| [SkillRefiner v5](skillrefiner/README.md) | 192 | 681 | 2,304 | 2,304 | 29.56% | 190 |
| [Trace2Skill](trace2skill/README.md) | 192 | 446 | 2,304 | 2,304 | 19.36% | 263 |
| [SkillState L2](skill_state/README.md) | 15 | 52 | 180 | 180 | 28.89% | 52 |
| **Total** | 471 | 1,440 | 5,652 | 5,652 | 25.48% | 858 |

[All batches](../README.md) · [Instance results](../instance-results.csv) · [Case results](../case-results.csv)
