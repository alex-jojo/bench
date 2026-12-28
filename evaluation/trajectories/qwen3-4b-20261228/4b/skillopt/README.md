# SkillOpt v4 held-out results with Qwen3-4B skills

Qwen3-4B used [frozen Qwen3-4B skills](https://github.com/alex-jojo/bench/tree/03bc7906e900646161766754761deae46ebb3dcb/skills/4b%20skill/skillopt) at temperature 0. Each instance has 12 scored cases. The solver received no grading feedback.

| Group | Instances | Correct | Scored | Planned | Accuracy | Cases with format errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Dependency](dependency/) | 12 | 31 | 144 | 144 | 21.53% | 30 |
| **Total** | 12 | 31 | 144 | 144 | 21.53% | 30 |

Open [the FP01 instance report](dependency/FP01/metrics.json) or [case T01](dependency/FP01/cases/T01/episode.json). The [summary](summary.json) includes the source run for each instance and the number of instances carried into this batch.

## Instances

| Family | Instance | Correct | Scored | Cases with format errors |
| --- | --- | ---: | ---: | ---: |
| Dependency | [FP01](dependency/FP01/metrics.json) | 3 | 12 | 5 |
| Dependency | [FP02](dependency/FP02/metrics.json) | 2 | 12 | 1 |
| Dependency | [FP03](dependency/FP03/metrics.json) | 4 | 12 | 2 |
| Dependency | [FP04](dependency/FP04/metrics.json) | 1 | 12 | 4 |
| Dependency | [FP05](dependency/FP05/metrics.json) | 5 | 12 | 2 |
| Dependency | [FP06](dependency/FP06/metrics.json) | 2 | 12 | 1 |
| Dependency | [FP07](dependency/FP07/metrics.json) | 1 | 12 | 12 |
| Dependency | [FP08](dependency/FP08/metrics.json) | 1 | 12 | 0 |
| Dependency | [FP09](dependency/FP09/metrics.json) | 4 | 12 | 0 |
| Dependency | [FP10](dependency/FP10/metrics.json) | 0 | 12 | 2 |
| Dependency | [FP11](dependency/FP11/metrics.json) | 6 | 12 | 1 |
| Dependency | [FP12](dependency/FP12/metrics.json) | 2 | 12 | 0 |

[All batches](../../README.md) · [Writer overview](../README.md) · [Checksums](SHA256SUMS)
