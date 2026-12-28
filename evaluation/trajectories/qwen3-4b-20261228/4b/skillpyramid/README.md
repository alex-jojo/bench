# SkillPyramid held-out results with Qwen3-4B skills

Qwen3-4B used [frozen Qwen3-4B skills](https://github.com/alex-jojo/bench/tree/03bc7906e900646161766754761deae46ebb3dcb/skills/4b%20skill/skillpyramid) at temperature 0. Each instance has 12 scored cases. The solver received no grading feedback.

| Group | Instances | Correct | Scored | Planned | Accuracy | Cases with format errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Boolean](boolean/) | 15 | 43 | 180 | 180 | 23.89% | 16 |
| [Multi-select](multi_select/) | 2 | 2 | 24 | 24 | 8.33% | 0 |
| [Dependency](dependency/) | 17 | 41 | 204 | 204 | 20.10% | 31 |
| [State prediction](state_prediction/) | 2 | 17 | 24 | 24 | 70.83% | 0 |
| **Total** | 36 | 103 | 432 | 432 | 23.84% | 47 |

Open [the CO08 instance report](boolean/CO08/metrics.json) or [case Q01](boolean/CO08/cases/Q01/episode.json). The [summary](summary.json) includes the source run for each instance and the number of instances carried into this batch.

The [native multi-select trajectory](multi_select/MR04/cases/Q01/trajectory.json) and its [episode](multi_select/MR04/cases/Q01/episode.json) represent one scored interaction.

## Instances

| Family | Instance | Correct | Scored | Cases with format errors |
| --- | --- | ---: | ---: | ---: |
| Boolean | [CO08](boolean/CO08/metrics.json) | 2 | 12 | 1 |
| Boolean | [HT02](boolean/HT02/metrics.json) | 2 | 12 | 2 |
| Boolean | [HT04](boolean/HT04/metrics.json) | 1 | 12 | 6 |
| Boolean | [HT05](boolean/HT05/metrics.json) | 3 | 12 | 0 |
| Boolean | [HT10](boolean/HT10/metrics.json) | 5 | 12 | 0 |
| Boolean | [HT12](boolean/HT12/metrics.json) | 3 | 12 | 1 |
| Boolean | [MX03](boolean/MX03/metrics.json) | 4 | 12 | 1 |
| Boolean | [MX08](boolean/MX08/metrics.json) | 4 | 12 | 1 |
| Boolean | [MX10](boolean/MX10/metrics.json) | 4 | 12 | 0 |
| Boolean | [MX11](boolean/MX11/metrics.json) | 3 | 12 | 0 |
| Boolean | [OD03](boolean/OD03/metrics.json) | 3 | 12 | 3 |
| Boolean | [OD04](boolean/OD04/metrics.json) | 2 | 12 | 0 |
| Boolean | [OD05](boolean/OD05/metrics.json) | 6 | 12 | 0 |
| Boolean | [OD09](boolean/OD09/metrics.json) | 1 | 12 | 1 |
| Boolean | [OD10](boolean/OD10/metrics.json) | 0 | 12 | 0 |
| Dependency | [CU01](dependency/CU01/metrics.json) | 3 | 12 | 2 |
| Dependency | [CU04](dependency/CU04/metrics.json) | 5 | 12 | 0 |
| Dependency | [CU09](dependency/CU09/metrics.json) | 4 | 12 | 2 |
| Dependency | [FP01](dependency/FP01/metrics.json) | 1 | 12 | 1 |
| Dependency | [FP02](dependency/FP02/metrics.json) | 4 | 12 | 1 |
| Dependency | [FP03](dependency/FP03/metrics.json) | 1 | 12 | 2 |
| Dependency | [FP04](dependency/FP04/metrics.json) | 2 | 12 | 3 |
| Dependency | [FP05](dependency/FP05/metrics.json) | 2 | 12 | 2 |
| Dependency | [FP06](dependency/FP06/metrics.json) | 2 | 12 | 2 |
| Dependency | [FP07](dependency/FP07/metrics.json) | 1 | 12 | 3 |
| Dependency | [FP08](dependency/FP08/metrics.json) | 1 | 12 | 2 |
| Dependency | [FP09](dependency/FP09/metrics.json) | 4 | 12 | 3 |
| Dependency | [FP10](dependency/FP10/metrics.json) | 1 | 12 | 1 |
| Dependency | [FP11](dependency/FP11/metrics.json) | 3 | 12 | 2 |
| Dependency | [FP12](dependency/FP12/metrics.json) | 3 | 12 | 2 |
| Dependency | [R01](dependency/R01/metrics.json) | 1 | 12 | 3 |
| Dependency | [W12](dependency/W12/metrics.json) | 3 | 12 | 0 |
| Multi-select | [MR04](multi_select/MR04/metrics.json) | 2 | 12 | 0 |
| Multi-select | [OL01](multi_select/OL01/metrics.json) | 0 | 12 | 0 |
| State prediction | [TK01](state_prediction/TK01/metrics.json) | 7 | 12 | 0 |
| State prediction | [TK08](state_prediction/TK08/metrics.json) | 10 | 12 | 0 |

[All batches](../../README.md) · [Writer overview](../README.md) · [Checksums](SHA256SUMS)
