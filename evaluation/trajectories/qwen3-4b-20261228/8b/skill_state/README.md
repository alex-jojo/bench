# SkillState L2 held-out results with Qwen3-8B skills

Qwen3-4B used [frozen Qwen3-8B skills](https://github.com/alex-jojo/bench/tree/00a9d513e5af8421e77482a0466a1bdcafb6f769/skills/8b%20skill/skillstate/L2) at temperature 0. Each instance has 12 scored cases. The solver received no grading feedback.

| Group | Instances | Correct | Scored | Planned | Accuracy | Cases with format errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Dependency](dependency/) | 13 | 40 | 156 | 156 | 25.64% | 48 |
| [State prediction](state_prediction/) | 2 | 12 | 24 | 24 | 50.00% | 4 |
| **Total** | 15 | 52 | 180 | 180 | 28.89% | 52 |

Open [the CU07 instance report](dependency/CU07/metrics.json) or [case CU07-Q01](dependency/CU07/cases/CU07-Q01/episode.json). The [summary](summary.json) includes the source run for each instance and the number of instances carried into this batch.

## Instances

| Family | Instance | Correct | Scored | Cases with format errors |
| --- | --- | ---: | ---: | ---: |
| Dependency | [CU07](dependency/CU07/metrics.json) | 5 | 12 | 0 |
| Dependency | [FP01](dependency/FP01/metrics.json) | 6 | 12 | 1 |
| Dependency | [FP02](dependency/FP02/metrics.json) | 6 | 12 | 0 |
| Dependency | [FP03](dependency/FP03/metrics.json) | 2 | 12 | 2 |
| Dependency | [FP04](dependency/FP04/metrics.json) | 1 | 12 | 0 |
| Dependency | [FP05](dependency/FP05/metrics.json) | 2 | 12 | 11 |
| Dependency | [FP06](dependency/FP06/metrics.json) | 5 | 12 | 4 |
| Dependency | [FP07](dependency/FP07/metrics.json) | 1 | 12 | 4 |
| Dependency | [FP08](dependency/FP08/metrics.json) | 1 | 12 | 1 |
| Dependency | [FP09](dependency/FP09/metrics.json) | 2 | 12 | 9 |
| Dependency | [FP10](dependency/FP10/metrics.json) | 3 | 12 | 10 |
| Dependency | [FP11](dependency/FP11/metrics.json) | 5 | 12 | 0 |
| Dependency | [FP12](dependency/FP12/metrics.json) | 1 | 12 | 6 |
| State prediction | [P01](state_prediction/P01/metrics.json) | 12 | 12 | 0 |
| State prediction | [R01](state_prediction/R01/metrics.json) | 0 | 12 | 4 |

[All batches](../../README.md) · [Writer overview](../README.md) · [Checksums](SHA256SUMS)
