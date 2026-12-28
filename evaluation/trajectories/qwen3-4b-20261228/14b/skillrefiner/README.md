# SkillRefiner v5 held-out results with Qwen3-14B skills

Qwen3-4B used [frozen Qwen3-14B skills](https://github.com/alex-jojo/bench/tree/00a9d513e5af8421e77482a0466a1bdcafb6f769/skills/14b%20skill/skillrefiner) at temperature 0. Each instance has 12 scored cases. The solver received no grading feedback.

| Group | Instances | Correct | Scored | Planned | Accuracy | Cases with format errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Boolean](boolean/) | 48 | 182 | 576 | 576 | 31.60% | 9 |
| [Multi-select](multi_select/) | 48 | 135 | 576 | 576 | 23.44% | 0 |
| [Dependency](dependency/) | 48 | 208 | 576 | 576 | 36.11% | 159 |
| [State prediction](state_prediction/) | 48 | 384 | 576 | 576 | 66.67% | 39 |
| **Total** | 192 | 909 | 2,304 | 2,304 | 39.45% | 207 |

SkillRefiner v5 reports 192 complete and 0 partial refinement formats. This describes the writer output. Scoring covers every listed case.

Open [the CO01 instance report](boolean/CO01/metrics.json) or [case Q01](boolean/CO01/cases/Q01/episode.json). The [summary](summary.json) includes the source run for each instance and the number of instances carried into this batch.

The [native multi-select trajectory](multi_select/GB01/cases/Q01/trajectory.json) and its [episode](multi_select/GB01/cases/Q01/episode.json) represent one scored interaction.

## Instances

| Family | Instance | Correct | Scored | Cases with format errors |
| --- | --- | ---: | ---: | ---: |
| Boolean | [CO01](boolean/CO01/metrics.json) | 7 | 12 | 0 |
| Boolean | [CO02](boolean/CO02/metrics.json) | 2 | 12 | 1 |
| Boolean | [CO03](boolean/CO03/metrics.json) | 1 | 12 | 0 |
| Boolean | [CO04](boolean/CO04/metrics.json) | 6 | 12 | 0 |
| Boolean | [CO05](boolean/CO05/metrics.json) | 4 | 12 | 0 |
| Boolean | [CO06](boolean/CO06/metrics.json) | 3 | 12 | 0 |
| Boolean | [CO07](boolean/CO07/metrics.json) | 1 | 12 | 0 |
| Boolean | [CO08](boolean/CO08/metrics.json) | 2 | 12 | 0 |
| Boolean | [CO09](boolean/CO09/metrics.json) | 4 | 12 | 0 |
| Boolean | [CO10](boolean/CO10/metrics.json) | 2 | 12 | 1 |
| Boolean | [CO11](boolean/CO11/metrics.json) | 6 | 12 | 0 |
| Boolean | [CO12](boolean/CO12/metrics.json) | 4 | 12 | 1 |
| Boolean | [HT01](boolean/HT01/metrics.json) | 2 | 12 | 0 |
| Boolean | [HT02](boolean/HT02/metrics.json) | 2 | 12 | 0 |
| Boolean | [HT03](boolean/HT03/metrics.json) | 5 | 12 | 1 |
| Boolean | [HT04](boolean/HT04/metrics.json) | 6 | 12 | 0 |
| Boolean | [HT05](boolean/HT05/metrics.json) | 1 | 12 | 0 |
| Boolean | [HT06](boolean/HT06/metrics.json) | 2 | 12 | 0 |
| Boolean | [HT07](boolean/HT07/metrics.json) | 4 | 12 | 1 |
| Boolean | [HT08](boolean/HT08/metrics.json) | 8 | 12 | 0 |
| Boolean | [HT09](boolean/HT09/metrics.json) | 5 | 12 | 4 |
| Boolean | [HT10](boolean/HT10/metrics.json) | 3 | 12 | 0 |
| Boolean | [HT11](boolean/HT11/metrics.json) | 2 | 12 | 0 |
| Boolean | [HT12](boolean/HT12/metrics.json) | 6 | 12 | 0 |
| Boolean | [MX01](boolean/MX01/metrics.json) | 3 | 12 | 0 |
| Boolean | [MX02](boolean/MX02/metrics.json) | 3 | 12 | 0 |
| Boolean | [MX03](boolean/MX03/metrics.json) | 6 | 12 | 0 |
| Boolean | [MX04](boolean/MX04/metrics.json) | 3 | 12 | 0 |
| Boolean | [MX05](boolean/MX05/metrics.json) | 4 | 12 | 0 |
| Boolean | [MX06](boolean/MX06/metrics.json) | 6 | 12 | 0 |
| Boolean | [MX07](boolean/MX07/metrics.json) | 4 | 12 | 0 |
| Boolean | [MX08](boolean/MX08/metrics.json) | 7 | 12 | 0 |
| Boolean | [MX09](boolean/MX09/metrics.json) | 6 | 12 | 0 |
| Boolean | [MX10](boolean/MX10/metrics.json) | 4 | 12 | 0 |
| Boolean | [MX11](boolean/MX11/metrics.json) | 3 | 12 | 0 |
| Boolean | [MX12](boolean/MX12/metrics.json) | 2 | 12 | 0 |
| Boolean | [OD01](boolean/OD01/metrics.json) | 3 | 12 | 0 |
| Boolean | [OD02](boolean/OD02/metrics.json) | 4 | 12 | 0 |
| Boolean | [OD03](boolean/OD03/metrics.json) | 0 | 12 | 0 |
| Boolean | [OD04](boolean/OD04/metrics.json) | 2 | 12 | 0 |
| Boolean | [OD05](boolean/OD05/metrics.json) | 4 | 12 | 0 |
| Boolean | [OD06](boolean/OD06/metrics.json) | 2 | 12 | 0 |
| Boolean | [OD07](boolean/OD07/metrics.json) | 8 | 12 | 0 |
| Boolean | [OD08](boolean/OD08/metrics.json) | 6 | 12 | 0 |
| Boolean | [OD09](boolean/OD09/metrics.json) | 4 | 12 | 0 |
| Boolean | [OD10](boolean/OD10/metrics.json) | 3 | 12 | 0 |
| Boolean | [OD11](boolean/OD11/metrics.json) | 3 | 12 | 0 |
| Boolean | [OD12](boolean/OD12/metrics.json) | 4 | 12 | 0 |
| Dependency | [CU01](dependency/CU01/metrics.json) | 6 | 12 | 0 |
| Dependency | [CU02](dependency/CU02/metrics.json) | 4 | 12 | 0 |
| Dependency | [CU03](dependency/CU03/metrics.json) | 10 | 12 | 0 |
| Dependency | [CU04](dependency/CU04/metrics.json) | 7 | 12 | 1 |
| Dependency | [CU05](dependency/CU05/metrics.json) | 4 | 12 | 12 |
| Dependency | [CU06](dependency/CU06/metrics.json) | 12 | 12 | 1 |
| Dependency | [CU07](dependency/CU07/metrics.json) | 11 | 12 | 3 |
| Dependency | [CU08](dependency/CU08/metrics.json) | 4 | 12 | 0 |
| Dependency | [CU09](dependency/CU09/metrics.json) | 11 | 12 | 2 |
| Dependency | [CU10](dependency/CU10/metrics.json) | 1 | 12 | 0 |
| Dependency | [CU11](dependency/CU11/metrics.json) | 11 | 12 | 1 |
| Dependency | [CU12](dependency/CU12/metrics.json) | 4 | 12 | 0 |
| Dependency | [FP01](dependency/FP01/metrics.json) | 7 | 12 | 2 |
| Dependency | [FP02](dependency/FP02/metrics.json) | 3 | 12 | 12 |
| Dependency | [FP03](dependency/FP03/metrics.json) | 2 | 12 | 10 |
| Dependency | [FP04](dependency/FP04/metrics.json) | 2 | 12 | 4 |
| Dependency | [FP05](dependency/FP05/metrics.json) | 6 | 12 | 7 |
| Dependency | [FP06](dependency/FP06/metrics.json) | 1 | 12 | 0 |
| Dependency | [FP07](dependency/FP07/metrics.json) | 3 | 12 | 0 |
| Dependency | [FP08](dependency/FP08/metrics.json) | 1 | 12 | 0 |
| Dependency | [FP09](dependency/FP09/metrics.json) | 1 | 12 | 1 |
| Dependency | [FP10](dependency/FP10/metrics.json) | 3 | 12 | 1 |
| Dependency | [FP11](dependency/FP11/metrics.json) | 2 | 12 | 3 |
| Dependency | [FP12](dependency/FP12/metrics.json) | 1 | 12 | 5 |
| Dependency | [R01](dependency/R01/metrics.json) | 3 | 12 | 1 |
| Dependency | [R02](dependency/R02/metrics.json) | 3 | 12 | 3 |
| Dependency | [R03](dependency/R03/metrics.json) | 7 | 12 | 4 |
| Dependency | [R04](dependency/R04/metrics.json) | 2 | 12 | 3 |
| Dependency | [R05](dependency/R05/metrics.json) | 2 | 12 | 1 |
| Dependency | [R06](dependency/R06/metrics.json) | 1 | 12 | 12 |
| Dependency | [R07](dependency/R07/metrics.json) | 5 | 12 | 1 |
| Dependency | [R08](dependency/R08/metrics.json) | 0 | 12 | 1 |
| Dependency | [R09](dependency/R09/metrics.json) | 0 | 12 | 2 |
| Dependency | [R10](dependency/R10/metrics.json) | 0 | 12 | 12 |
| Dependency | [R11](dependency/R11/metrics.json) | 3 | 12 | 8 |
| Dependency | [R12](dependency/R12/metrics.json) | 0 | 12 | 0 |
| Dependency | [W01](dependency/W01/metrics.json) | 7 | 12 | 1 |
| Dependency | [W02](dependency/W02/metrics.json) | 11 | 12 | 3 |
| Dependency | [W03](dependency/W03/metrics.json) | 3 | 12 | 1 |
| Dependency | [W04](dependency/W04/metrics.json) | 4 | 12 | 3 |
| Dependency | [W05](dependency/W05/metrics.json) | 9 | 12 | 2 |
| Dependency | [W06](dependency/W06/metrics.json) | 1 | 12 | 1 |
| Dependency | [W07](dependency/W07/metrics.json) | 1 | 12 | 7 |
| Dependency | [W08](dependency/W08/metrics.json) | 6 | 12 | 9 |
| Dependency | [W09](dependency/W09/metrics.json) | 3 | 12 | 6 |
| Dependency | [W10](dependency/W10/metrics.json) | 6 | 12 | 5 |
| Dependency | [W11](dependency/W11/metrics.json) | 5 | 12 | 6 |
| Dependency | [W12](dependency/W12/metrics.json) | 9 | 12 | 2 |
| Multi-select | [GB01](multi_select/GB01/metrics.json) | 2 | 12 | 0 |
| Multi-select | [GB02](multi_select/GB02/metrics.json) | 6 | 12 | 0 |
| Multi-select | [GB03](multi_select/GB03/metrics.json) | 5 | 12 | 0 |
| Multi-select | [GB04](multi_select/GB04/metrics.json) | 7 | 12 | 0 |
| Multi-select | [GB05](multi_select/GB05/metrics.json) | 8 | 12 | 0 |
| Multi-select | [GB06](multi_select/GB06/metrics.json) | 1 | 12 | 0 |
| Multi-select | [GB07](multi_select/GB07/metrics.json) | 1 | 12 | 0 |
| Multi-select | [GB08](multi_select/GB08/metrics.json) | 5 | 12 | 0 |
| Multi-select | [GB09](multi_select/GB09/metrics.json) | 0 | 12 | 0 |
| Multi-select | [GB10](multi_select/GB10/metrics.json) | 7 | 12 | 0 |
| Multi-select | [GB11](multi_select/GB11/metrics.json) | 6 | 12 | 0 |
| Multi-select | [GB12](multi_select/GB12/metrics.json) | 7 | 12 | 0 |
| Multi-select | [MR01](multi_select/MR01/metrics.json) | 7 | 12 | 0 |
| Multi-select | [MR02](multi_select/MR02/metrics.json) | 4 | 12 | 0 |
| Multi-select | [MR03](multi_select/MR03/metrics.json) | 4 | 12 | 0 |
| Multi-select | [MR04](multi_select/MR04/metrics.json) | 4 | 12 | 0 |
| Multi-select | [MR05](multi_select/MR05/metrics.json) | 9 | 12 | 0 |
| Multi-select | [MR06](multi_select/MR06/metrics.json) | 2 | 12 | 0 |
| Multi-select | [MR07](multi_select/MR07/metrics.json) | 5 | 12 | 0 |
| Multi-select | [MR08](multi_select/MR08/metrics.json) | 4 | 12 | 0 |
| Multi-select | [MR09](multi_select/MR09/metrics.json) | 2 | 12 | 0 |
| Multi-select | [MR10](multi_select/MR10/metrics.json) | 5 | 12 | 0 |
| Multi-select | [MR11](multi_select/MR11/metrics.json) | 1 | 12 | 0 |
| Multi-select | [MR12](multi_select/MR12/metrics.json) | 2 | 12 | 0 |
| Multi-select | [OL01](multi_select/OL01/metrics.json) | 0 | 12 | 0 |
| Multi-select | [OL02](multi_select/OL02/metrics.json) | 0 | 12 | 0 |
| Multi-select | [OL03](multi_select/OL03/metrics.json) | 0 | 12 | 0 |
| Multi-select | [OL04](multi_select/OL04/metrics.json) | 0 | 12 | 0 |
| Multi-select | [OL05](multi_select/OL05/metrics.json) | 0 | 12 | 0 |
| Multi-select | [OL06](multi_select/OL06/metrics.json) | 0 | 12 | 0 |
| Multi-select | [OL07](multi_select/OL07/metrics.json) | 0 | 12 | 0 |
| Multi-select | [OL08](multi_select/OL08/metrics.json) | 0 | 12 | 0 |
| Multi-select | [OL09](multi_select/OL09/metrics.json) | 0 | 12 | 0 |
| Multi-select | [OL10](multi_select/OL10/metrics.json) | 0 | 12 | 0 |
| Multi-select | [OL11](multi_select/OL11/metrics.json) | 0 | 12 | 0 |
| Multi-select | [OL12](multi_select/OL12/metrics.json) | 0 | 12 | 0 |
| Multi-select | [PR01](multi_select/PR01/metrics.json) | 3 | 12 | 0 |
| Multi-select | [PR02](multi_select/PR02/metrics.json) | 0 | 12 | 0 |
| Multi-select | [PR03](multi_select/PR03/metrics.json) | 3 | 12 | 0 |
| Multi-select | [PR04](multi_select/PR04/metrics.json) | 4 | 12 | 0 |
| Multi-select | [PR05](multi_select/PR05/metrics.json) | 2 | 12 | 0 |
| Multi-select | [PR06](multi_select/PR06/metrics.json) | 0 | 12 | 0 |
| Multi-select | [PR07](multi_select/PR07/metrics.json) | 12 | 12 | 0 |
| Multi-select | [PR08](multi_select/PR08/metrics.json) | 0 | 12 | 0 |
| Multi-select | [PR09](multi_select/PR09/metrics.json) | 1 | 12 | 0 |
| Multi-select | [PR10](multi_select/PR10/metrics.json) | 0 | 12 | 0 |
| Multi-select | [PR11](multi_select/PR11/metrics.json) | 4 | 12 | 0 |
| Multi-select | [PR12](multi_select/PR12/metrics.json) | 2 | 12 | 0 |
| State prediction | [P01](state_prediction/P01/metrics.json) | 10 | 12 | 0 |
| State prediction | [P02](state_prediction/P02/metrics.json) | 11 | 12 | 1 |
| State prediction | [P03](state_prediction/P03/metrics.json) | 11 | 12 | 0 |
| State prediction | [P04](state_prediction/P04/metrics.json) | 7 | 12 | 0 |
| State prediction | [P05](state_prediction/P05/metrics.json) | 10 | 12 | 0 |
| State prediction | [P06](state_prediction/P06/metrics.json) | 9 | 12 | 1 |
| State prediction | [P07](state_prediction/P07/metrics.json) | 5 | 12 | 0 |
| State prediction | [P08](state_prediction/P08/metrics.json) | 6 | 12 | 0 |
| State prediction | [P09](state_prediction/P09/metrics.json) | 7 | 12 | 0 |
| State prediction | [P10](state_prediction/P10/metrics.json) | 9 | 12 | 0 |
| State prediction | [P11](state_prediction/P11/metrics.json) | 8 | 12 | 0 |
| State prediction | [P12](state_prediction/P12/metrics.json) | 5 | 12 | 0 |
| State prediction | [Q01](state_prediction/Q01/metrics.json) | 12 | 12 | 0 |
| State prediction | [Q02](state_prediction/Q02/metrics.json) | 9 | 12 | 2 |
| State prediction | [Q03](state_prediction/Q03/metrics.json) | 5 | 12 | 1 |
| State prediction | [Q04](state_prediction/Q04/metrics.json) | 4 | 12 | 1 |
| State prediction | [Q05](state_prediction/Q05/metrics.json) | 0 | 12 | 12 |
| State prediction | [Q06](state_prediction/Q06/metrics.json) | 4 | 12 | 2 |
| State prediction | [Q07](state_prediction/Q07/metrics.json) | 3 | 12 | 2 |
| State prediction | [Q08](state_prediction/Q08/metrics.json) | 4 | 12 | 0 |
| State prediction | [Q09](state_prediction/Q09/metrics.json) | 3 | 12 | 3 |
| State prediction | [Q10](state_prediction/Q10/metrics.json) | 7 | 12 | 0 |
| State prediction | [Q11](state_prediction/Q11/metrics.json) | 5 | 12 | 2 |
| State prediction | [Q12](state_prediction/Q12/metrics.json) | 3 | 12 | 3 |
| State prediction | [R01](state_prediction/R01/metrics.json) | 8 | 12 | 0 |
| State prediction | [R02](state_prediction/R02/metrics.json) | 6 | 12 | 0 |
| State prediction | [R03](state_prediction/R03/metrics.json) | 11 | 12 | 0 |
| State prediction | [R04](state_prediction/R04/metrics.json) | 9 | 12 | 0 |
| State prediction | [R05](state_prediction/R05/metrics.json) | 7 | 12 | 0 |
| State prediction | [R06](state_prediction/R06/metrics.json) | 8 | 12 | 0 |
| State prediction | [R07](state_prediction/R07/metrics.json) | 12 | 12 | 0 |
| State prediction | [R08](state_prediction/R08/metrics.json) | 7 | 12 | 2 |
| State prediction | [R09](state_prediction/R09/metrics.json) | 12 | 12 | 0 |
| State prediction | [R10](state_prediction/R10/metrics.json) | 0 | 12 | 1 |
| State prediction | [R11](state_prediction/R11/metrics.json) | 9 | 12 | 0 |
| State prediction | [R12](state_prediction/R12/metrics.json) | 5 | 12 | 0 |
| State prediction | [TK01](state_prediction/TK01/metrics.json) | 9 | 12 | 0 |
| State prediction | [TK02](state_prediction/TK02/metrics.json) | 10 | 12 | 0 |
| State prediction | [TK03](state_prediction/TK03/metrics.json) | 10 | 12 | 2 |
| State prediction | [TK04](state_prediction/TK04/metrics.json) | 11 | 12 | 1 |
| State prediction | [TK05](state_prediction/TK05/metrics.json) | 12 | 12 | 0 |
| State prediction | [TK06](state_prediction/TK06/metrics.json) | 12 | 12 | 0 |
| State prediction | [TK07](state_prediction/TK07/metrics.json) | 12 | 12 | 0 |
| State prediction | [TK08](state_prediction/TK08/metrics.json) | 12 | 12 | 0 |
| State prediction | [TK09](state_prediction/TK09/metrics.json) | 10 | 12 | 2 |
| State prediction | [TK10](state_prediction/TK10/metrics.json) | 11 | 12 | 1 |
| State prediction | [TK11](state_prediction/TK11/metrics.json) | 12 | 12 | 0 |
| State prediction | [TK12](state_prediction/TK12/metrics.json) | 12 | 12 | 0 |

[All batches](../../README.md) · [Writer overview](../README.md) · [Checksums](SHA256SUMS)
