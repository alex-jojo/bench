# Qwen Merge20 held-out results with Qwen3-8B skills

Qwen3-4B used [frozen Qwen3-8B skills](https://github.com/alex-jojo/bench/tree/00a9d513e5af8421e77482a0466a1bdcafb6f769/skills/8b%20skill/qwen_merge20) at temperature 0. Each instance has 12 scored cases. The solver received no grading feedback.

| Group | Instances | Correct | Scored | Planned | Accuracy | Cases with format errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Dependency](dependency/) | 12 | 52 | 144 | 144 | 36.11% | 59 |
| **Total** | 12 | 52 | 144 | 144 | 36.11% | 59 |

Open [the FP01 instance report](dependency/FP01/metrics.json) or [case T01](dependency/FP01/cases/T01/episode.json). The [summary](summary.json) includes the source run for each instance and the number of instances carried into this batch.

## Instances

| Family | Instance | Correct | Scored | Cases with format errors |
| --- | --- | ---: | ---: | ---: |
| Dependency | [FP01](dependency/FP01/metrics.json) | 9 | 12 | 0 |
| Dependency | [FP02](dependency/FP02/metrics.json) | 9 | 12 | 2 |
| Dependency | [FP03](dependency/FP03/metrics.json) | 2 | 12 | 4 |
| Dependency | [FP04](dependency/FP04/metrics.json) | 2 | 12 | 2 |
| Dependency | [FP05](dependency/FP05/metrics.json) | 8 | 12 | 7 |
| Dependency | [FP06](dependency/FP06/metrics.json) | 3 | 12 | 3 |
| Dependency | [FP07](dependency/FP07/metrics.json) | 7 | 12 | 2 |
| Dependency | [FP08](dependency/FP08/metrics.json) | 0 | 12 | 12 |
| Dependency | [FP09](dependency/FP09/metrics.json) | 1 | 12 | 9 |
| Dependency | [FP10](dependency/FP10/metrics.json) | 6 | 12 | 3 |
| Dependency | [FP11](dependency/FP11/metrics.json) | 3 | 12 | 4 |
| Dependency | [FP12](dependency/FP12/metrics.json) | 2 | 12 | 11 |

[All batches](../../README.md) · [Writer overview](../README.md) · [Checksums](SHA256SUMS)
