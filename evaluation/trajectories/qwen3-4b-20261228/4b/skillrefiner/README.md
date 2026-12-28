# SkillRefiner v5 held-out results with Qwen3-4B skills

Qwen3-4B used [frozen Qwen3-4B skills](https://github.com/alex-jojo/bench/tree/03bc7906e900646161766754761deae46ebb3dcb/skills/4b%20skill/skillrefiner) at temperature 0. Each instance has 12 scored cases. The solver received no grading feedback.

| Group | Instances | Correct | Scored | Planned | Accuracy | Cases with format errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Boolean](boolean/) | 11 | 38 | 132 | 132 | 28.79% | 4 |
| [Multi-select](multi_select/) | 1 | 0 | 12 | 12 | 0.00% | 0 |
| [Dependency](dependency/) | 19 | 23 | 228 | 228 | 10.09% | 52 |
| [State prediction](state_prediction/) | 4 | 9 | 48 | 48 | 18.75% | 0 |
| **Total** | 35 | 70 | 420 | 420 | 16.67% | 56 |

SkillRefiner v5 reports 34 complete and 1 partial refinement formats. This describes the writer output. Scoring covers every listed case.

Open [the CO01 instance report](boolean/CO01/metrics.json) or [case Q01](boolean/CO01/cases/Q01/episode.json). The [summary](summary.json) includes the source run for each instance and the number of instances carried into this batch.

The [native multi-select trajectory](multi_select/OL12/cases/Q01/trajectory.json) and its [episode](multi_select/OL12/cases/Q01/episode.json) represent one scored interaction.

## Instances

| Family | Instance | Correct | Scored | Cases with format errors |
| --- | --- | ---: | ---: | ---: |
| Boolean | [CO01](boolean/CO01/metrics.json) | 4 | 12 | 1 |
| Boolean | [CO03](boolean/CO03/metrics.json) | 2 | 12 | 2 |
| Boolean | [CO06](boolean/CO06/metrics.json) | 3 | 12 | 0 |
| Boolean | [MX02](boolean/MX02/metrics.json) | 4 | 12 | 0 |
| Boolean | [MX05](boolean/MX05/metrics.json) | 3 | 12 | 0 |
| Boolean | [MX06](boolean/MX06/metrics.json) | 7 | 12 | 1 |
| Boolean | [MX08](boolean/MX08/metrics.json) | 3 | 12 | 0 |
| Boolean | [MX09](boolean/MX09/metrics.json) | 5 | 12 | 0 |
| Boolean | [MX10](boolean/MX10/metrics.json) | 1 | 12 | 0 |
| Boolean | [MX12](boolean/MX12/metrics.json) | 4 | 12 | 0 |
| Boolean | [OD09](boolean/OD09/metrics.json) | 2 | 12 | 0 |
| Dependency | [CU05](dependency/CU05/metrics.json) | 2 | 12 | 5 |
| Dependency | [CU07](dependency/CU07/metrics.json) | 4 | 12 | 0 |
| Dependency | [FP01](dependency/FP01/metrics.json) | 2 | 12 | 2 |
| Dependency | [FP02](dependency/FP02/metrics.json) | 0 | 12 | 0 |
| Dependency | [FP03](dependency/FP03/metrics.json) | 0 | 12 | 4 |
| Dependency | [FP04](dependency/FP04/metrics.json) | 2 | 12 | 1 |
| Dependency | [FP05](dependency/FP05/metrics.json) | 2 | 12 | 3 |
| Dependency | [FP06](dependency/FP06/metrics.json) | 1 | 12 | 0 |
| Dependency | [FP07](dependency/FP07/metrics.json) | 0 | 12 | 0 |
| Dependency | [FP08](dependency/FP08/metrics.json) | 1 | 12 | 4 |
| Dependency | [FP09](dependency/FP09/metrics.json) | 1 | 12 | 3 |
| Dependency | [FP10](dependency/FP10/metrics.json) | 2 | 12 | 2 |
| Dependency | [FP11](dependency/FP11/metrics.json) | 0 | 12 | 3 |
| Dependency | [FP12](dependency/FP12/metrics.json) | 1 | 12 | 0 |
| Dependency | [R03](dependency/R03/metrics.json) | 1 | 12 | 4 |
| Dependency | [W04](dependency/W04/metrics.json) | 1 | 12 | 3 |
| Dependency | [W06](dependency/W06/metrics.json) | 1 | 12 | 1 |
| Dependency | [W08](dependency/W08/metrics.json) | 0 | 12 | 5 |
| Dependency | [W12](dependency/W12/metrics.json) | 2 | 12 | 12 |
| Multi-select | [OL12](multi_select/OL12/metrics.json) | 0 | 12 | 0 |
| State prediction | [P09](state_prediction/P09/metrics.json) | 4 | 12 | 0 |
| State prediction | [P12](state_prediction/P12/metrics.json) | 4 | 12 | 0 |
| State prediction | [Q03](state_prediction/Q03/metrics.json) | 0 | 12 | 0 |
| State prediction | [R03](state_prediction/R03/metrics.json) | 1 | 12 | 0 |

[All batches](../../README.md) · [Writer overview](../README.md) · [Checksums](SHA256SUMS)
