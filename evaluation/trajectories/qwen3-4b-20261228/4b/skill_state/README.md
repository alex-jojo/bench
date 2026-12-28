# SkillState L2 held-out results with Qwen3-4B skills

Qwen3-4B used [frozen Qwen3-4B skills](https://github.com/alex-jojo/bench/tree/03bc7906e900646161766754761deae46ebb3dcb/skills/4b%20skill/skillstate/L2) at temperature 0. Each instance has 12 scored cases. The solver received no grading feedback.

| Group | Instances | Correct | Scored | Planned | Accuracy | Cases with format errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Multi-select](multi_select/) | 2 | 1 | 24 | 24 | 4.17% | 0 |
| [Dependency](dependency/) | 14 | 24 | 168 | 168 | 14.29% | 50 |
| [State prediction](state_prediction/) | 8 | 68 | 96 | 96 | 70.83% | 4 |
| **Total** | 24 | 93 | 288 | 288 | 32.29% | 54 |

Open [the FP01 instance report](dependency/FP01/metrics.json) or [case T01](dependency/FP01/cases/T01/episode.json). The [summary](summary.json) includes the source run for each instance and the number of instances carried into this batch.

The [native multi-select trajectory](multi_select/OL05/cases/Q01/trajectory.json) and its [episode](multi_select/OL05/cases/Q01/episode.json) represent one scored interaction.

## Instances

| Family | Instance | Correct | Scored | Cases with format errors |
| --- | --- | ---: | ---: | ---: |
| Dependency | [FP01](dependency/FP01/metrics.json) | 2 | 12 | 11 |
| Dependency | [FP02](dependency/FP02/metrics.json) | 3 | 12 | 0 |
| Dependency | [FP03](dependency/FP03/metrics.json) | 1 | 12 | 0 |
| Dependency | [FP04](dependency/FP04/metrics.json) | 1 | 12 | 12 |
| Dependency | [FP05](dependency/FP05/metrics.json) | 1 | 12 | 1 |
| Dependency | [FP06](dependency/FP06/metrics.json) | 6 | 12 | 0 |
| Dependency | [FP07](dependency/FP07/metrics.json) | 1 | 12 | 11 |
| Dependency | [FP08](dependency/FP08/metrics.json) | 0 | 12 | 2 |
| Dependency | [FP09](dependency/FP09/metrics.json) | 2 | 12 | 0 |
| Dependency | [FP10](dependency/FP10/metrics.json) | 2 | 12 | 0 |
| Dependency | [FP11](dependency/FP11/metrics.json) | 1 | 12 | 1 |
| Dependency | [FP12](dependency/FP12/metrics.json) | 1 | 12 | 0 |
| Dependency | [W10](dependency/W10/metrics.json) | 2 | 12 | 3 |
| Dependency | [W12](dependency/W12/metrics.json) | 1 | 12 | 9 |
| Multi-select | [OL05](multi_select/OL05/metrics.json) | 0 | 12 | 0 |
| Multi-select | [OL08](multi_select/OL08/metrics.json) | 1 | 12 | 0 |
| State prediction | [P08](state_prediction/P08/metrics.json) | 11 | 12 | 0 |
| State prediction | [Q02](state_prediction/Q02/metrics.json) | 7 | 12 | 0 |
| State prediction | [Q05](state_prediction/Q05/metrics.json) | 6 | 12 | 1 |
| State prediction | [Q09](state_prediction/Q09/metrics.json) | 3 | 12 | 2 |
| State prediction | [TK07](state_prediction/TK07/metrics.json) | 12 | 12 | 0 |
| State prediction | [TK08](state_prediction/TK08/metrics.json) | 9 | 12 | 0 |
| State prediction | [TK11](state_prediction/TK11/metrics.json) | 12 | 12 | 0 |
| State prediction | [TK12](state_prediction/TK12/metrics.json) | 8 | 12 | 1 |

[All batches](../../README.md) · [Writer overview](../README.md) · [Checksums](SHA256SUMS)
