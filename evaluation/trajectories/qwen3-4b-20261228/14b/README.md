# Qwen3-4B evaluation of Qwen3-14B skills

All nine methods cover the same 192 instances across four families.

| Group | Instances | Correct | Scored | Planned | Accuracy | Cases with format errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen One](qwen_one/README.md) | 192 | 941 | 2,304 | 2,304 | 40.84% | 184 |
| [Qwen Twenty](qwen_twenty/README.md) | 192 | 911 | 2,304 | 2,304 | 39.54% | 319 |
| [Qwen Merge20](qwen_merge20/README.md) | 192 | 959 | 2,304 | 2,304 | 41.62% | 168 |
| [Top-5 retrieval](bge_top5/README.md) | 192 | 869 | 2,304 | 2,304 | 37.72% | 259 |
| [SkillPyramid](skillpyramid/README.md) | 192 | 755 | 2,304 | 2,304 | 32.77% | 122 |
| [SkillOpt v4](skillopt/README.md) | 192 | 841 | 2,304 | 2,304 | 36.50% | 128 |
| [SkillRefiner v5](skillrefiner/README.md) | 192 | 909 | 2,304 | 2,304 | 39.45% | 207 |
| [Trace2Skill](trace2skill/README.md) | 192 | 544 | 2,304 | 2,304 | 23.61% | 280 |
| [SkillState L2](skill_state/README.md) | 192 | 1,146 | 2,304 | 2,304 | 49.74% | 119 |
| **Total** | 1,728 | 7,875 | 20,736 | 20,736 | 37.98% | 1,786 |

[All batches](../README.md) · [Instance results](../instance-results.csv) · [Case results](../case-results.csv)
