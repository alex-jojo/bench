# SkillRefiner v5 held-out results with Qwen3-4B skills

Qwen3-4B used [frozen Qwen3-4B skills](https://github.com/alex-jojo/bench/tree/cecc9b839ed978c3bffa17aa0116c6ff2aabf109/skills/4b%20skill/skillrefiner) at temperature 0. Each instance has 12 scored cases. The solver received no grading feedback.

| Group | Instances | Correct | Scored | Planned | Accuracy | Cases with format errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Boolean](boolean/) | 37 | 124 | 444 | 444 | 27.93% | 31 |
| [Multi-select](multi_select/) | 47 | 118 | 564 | 564 | 20.92% | 0 |
| [Dependency](dependency/) | 29 | 91 | 348 | 348 | 26.15% | 63 |
| [State prediction](state_prediction/) | 44 | 163 | 528 | 528 | 30.87% | 18 |
| **Total** | 157 | 496 | 1,884 | 1,884 | 26.33% | 112 |

SkillRefiner v5 reports 151 complete and 6 partial refinement formats. This describes the writer output. Scoring covers every listed case.

Open [the CO02 instance report](boolean/CO02/metrics.json) or [case Q01](boolean/CO02/cases/Q01/episode.json). The [summary](summary.json) includes the source run for each instance.

The [native multi-select trajectory](multi_select/GB01/cases/Q01/trajectory.json) and its [episode](multi_select/GB01/cases/Q01/episode.json) represent one scored interaction.

## Instances

| Family | Instance | Correct | Scored | Cases with format errors |
| --- | --- | ---: | ---: | ---: |
| Boolean | [CO02](boolean/CO02/metrics.json) | 3 | 12 | 0 |
| Boolean | [CO04](boolean/CO04/metrics.json) | 6 | 12 | 0 |
| Boolean | [CO05](boolean/CO05/metrics.json) | 3 | 12 | 0 |
| Boolean | [CO07](boolean/CO07/metrics.json) | 3 | 12 | 3 |
| Boolean | [CO08](boolean/CO08/metrics.json) | 2 | 12 | 5 |
| Boolean | [CO09](boolean/CO09/metrics.json) | 6 | 12 | 0 |
| Boolean | [CO10](boolean/CO10/metrics.json) | 3 | 12 | 0 |
| Boolean | [CO11](boolean/CO11/metrics.json) | 6 | 12 | 0 |
| Boolean | [CO12](boolean/CO12/metrics.json) | 4 | 12 | 0 |
| Boolean | [HT01](boolean/HT01/metrics.json) | 3 | 12 | 2 |
| Boolean | [HT02](boolean/HT02/metrics.json) | 3 | 12 | 0 |
| Boolean | [HT03](boolean/HT03/metrics.json) | 4 | 12 | 1 |
| Boolean | [HT04](boolean/HT04/metrics.json) | 1 | 12 | 0 |
| Boolean | [HT05](boolean/HT05/metrics.json) | 3 | 12 | 0 |
| Boolean | [HT06](boolean/HT06/metrics.json) | 4 | 12 | 1 |
| Boolean | [HT07](boolean/HT07/metrics.json) | 3 | 12 | 3 |
| Boolean | [HT08](boolean/HT08/metrics.json) | 3 | 12 | 0 |
| Boolean | [HT09](boolean/HT09/metrics.json) | 0 | 12 | 3 |
| Boolean | [HT10](boolean/HT10/metrics.json) | 2 | 12 | 1 |
| Boolean | [HT11](boolean/HT11/metrics.json) | 4 | 12 | 2 |
| Boolean | [HT12](boolean/HT12/metrics.json) | 2 | 12 | 3 |
| Boolean | [MX01](boolean/MX01/metrics.json) | 1 | 12 | 0 |
| Boolean | [MX03](boolean/MX03/metrics.json) | 4 | 12 | 0 |
| Boolean | [MX04](boolean/MX04/metrics.json) | 3 | 12 | 1 |
| Boolean | [MX07](boolean/MX07/metrics.json) | 5 | 12 | 0 |
| Boolean | [MX11](boolean/MX11/metrics.json) | 4 | 12 | 0 |
| Boolean | [OD01](boolean/OD01/metrics.json) | 5 | 12 | 0 |
| Boolean | [OD02](boolean/OD02/metrics.json) | 3 | 12 | 4 |
| Boolean | [OD03](boolean/OD03/metrics.json) | 2 | 12 | 1 |
| Boolean | [OD04](boolean/OD04/metrics.json) | 3 | 12 | 0 |
| Boolean | [OD05](boolean/OD05/metrics.json) | 4 | 12 | 1 |
| Boolean | [OD06](boolean/OD06/metrics.json) | 7 | 12 | 0 |
| Boolean | [OD07](boolean/OD07/metrics.json) | 2 | 12 | 0 |
| Boolean | [OD08](boolean/OD08/metrics.json) | 1 | 12 | 0 |
| Boolean | [OD10](boolean/OD10/metrics.json) | 3 | 12 | 0 |
| Boolean | [OD11](boolean/OD11/metrics.json) | 3 | 12 | 0 |
| Boolean | [OD12](boolean/OD12/metrics.json) | 6 | 12 | 0 |
| Dependency | [CU01](dependency/CU01/metrics.json) | 11 | 12 | 1 |
| Dependency | [CU02](dependency/CU02/metrics.json) | 4 | 12 | 2 |
| Dependency | [CU03](dependency/CU03/metrics.json) | 3 | 12 | 4 |
| Dependency | [CU04](dependency/CU04/metrics.json) | 5 | 12 | 5 |
| Dependency | [CU06](dependency/CU06/metrics.json) | 7 | 12 | 5 |
| Dependency | [CU08](dependency/CU08/metrics.json) | 3 | 12 | 0 |
| Dependency | [CU09](dependency/CU09/metrics.json) | 5 | 12 | 1 |
| Dependency | [CU10](dependency/CU10/metrics.json) | 9 | 12 | 3 |
| Dependency | [CU11](dependency/CU11/metrics.json) | 3 | 12 | 0 |
| Dependency | [CU12](dependency/CU12/metrics.json) | 5 | 12 | 2 |
| Dependency | [R01](dependency/R01/metrics.json) | 1 | 12 | 0 |
| Dependency | [R02](dependency/R02/metrics.json) | 1 | 12 | 5 |
| Dependency | [R04](dependency/R04/metrics.json) | 0 | 12 | 1 |
| Dependency | [R05](dependency/R05/metrics.json) | 0 | 12 | 0 |
| Dependency | [R06](dependency/R06/metrics.json) | 2 | 12 | 4 |
| Dependency | [R07](dependency/R07/metrics.json) | 3 | 12 | 1 |
| Dependency | [R08](dependency/R08/metrics.json) | 0 | 12 | 2 |
| Dependency | [R09](dependency/R09/metrics.json) | 0 | 12 | 1 |
| Dependency | [R10](dependency/R10/metrics.json) | 0 | 12 | 5 |
| Dependency | [R11](dependency/R11/metrics.json) | 7 | 12 | 3 |
| Dependency | [R12](dependency/R12/metrics.json) | 0 | 12 | 1 |
| Dependency | [W01](dependency/W01/metrics.json) | 2 | 12 | 0 |
| Dependency | [W02](dependency/W02/metrics.json) | 3 | 12 | 9 |
| Dependency | [W03](dependency/W03/metrics.json) | 2 | 12 | 2 |
| Dependency | [W05](dependency/W05/metrics.json) | 3 | 12 | 1 |
| Dependency | [W07](dependency/W07/metrics.json) | 2 | 12 | 3 |
| Dependency | [W09](dependency/W09/metrics.json) | 0 | 12 | 0 |
| Dependency | [W10](dependency/W10/metrics.json) | 1 | 12 | 1 |
| Dependency | [W11](dependency/W11/metrics.json) | 9 | 12 | 1 |
| Multi-select | [GB01](multi_select/GB01/metrics.json) | 3 | 12 | 0 |
| Multi-select | [GB02](multi_select/GB02/metrics.json) | 2 | 12 | 0 |
| Multi-select | [GB03](multi_select/GB03/metrics.json) | 0 | 12 | 0 |
| Multi-select | [GB04](multi_select/GB04/metrics.json) | 5 | 12 | 0 |
| Multi-select | [GB05](multi_select/GB05/metrics.json) | 1 | 12 | 0 |
| Multi-select | [GB06](multi_select/GB06/metrics.json) | 0 | 12 | 0 |
| Multi-select | [GB07](multi_select/GB07/metrics.json) | 3 | 12 | 0 |
| Multi-select | [GB08](multi_select/GB08/metrics.json) | 0 | 12 | 0 |
| Multi-select | [GB09](multi_select/GB09/metrics.json) | 2 | 12 | 0 |
| Multi-select | [GB10](multi_select/GB10/metrics.json) | 3 | 12 | 0 |
| Multi-select | [GB11](multi_select/GB11/metrics.json) | 1 | 12 | 0 |
| Multi-select | [GB12](multi_select/GB12/metrics.json) | 2 | 12 | 0 |
| Multi-select | [MR01](multi_select/MR01/metrics.json) | 1 | 12 | 0 |
| Multi-select | [MR02](multi_select/MR02/metrics.json) | 4 | 12 | 0 |
| Multi-select | [MR03](multi_select/MR03/metrics.json) | 3 | 12 | 0 |
| Multi-select | [MR04](multi_select/MR04/metrics.json) | 1 | 12 | 0 |
| Multi-select | [MR05](multi_select/MR05/metrics.json) | 4 | 12 | 0 |
| Multi-select | [MR06](multi_select/MR06/metrics.json) | 6 | 12 | 0 |
| Multi-select | [MR07](multi_select/MR07/metrics.json) | 2 | 12 | 0 |
| Multi-select | [MR08](multi_select/MR08/metrics.json) | 3 | 12 | 0 |
| Multi-select | [MR09](multi_select/MR09/metrics.json) | 0 | 12 | 0 |
| Multi-select | [MR10](multi_select/MR10/metrics.json) | 2 | 12 | 0 |
| Multi-select | [MR11](multi_select/MR11/metrics.json) | 4 | 12 | 0 |
| Multi-select | [MR12](multi_select/MR12/metrics.json) | 0 | 12 | 0 |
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
| Multi-select | [PR01](multi_select/PR01/metrics.json) | 3 | 12 | 0 |
| Multi-select | [PR02](multi_select/PR02/metrics.json) | 2 | 12 | 0 |
| Multi-select | [PR03](multi_select/PR03/metrics.json) | 2 | 12 | 0 |
| Multi-select | [PR04](multi_select/PR04/metrics.json) | 3 | 12 | 0 |
| Multi-select | [PR05](multi_select/PR05/metrics.json) | 7 | 12 | 0 |
| Multi-select | [PR06](multi_select/PR06/metrics.json) | 8 | 12 | 0 |
| Multi-select | [PR07](multi_select/PR07/metrics.json) | 8 | 12 | 0 |
| Multi-select | [PR08](multi_select/PR08/metrics.json) | 12 | 12 | 0 |
| Multi-select | [PR09](multi_select/PR09/metrics.json) | 6 | 12 | 0 |
| Multi-select | [PR10](multi_select/PR10/metrics.json) | 4 | 12 | 0 |
| Multi-select | [PR11](multi_select/PR11/metrics.json) | 7 | 12 | 0 |
| Multi-select | [PR12](multi_select/PR12/metrics.json) | 4 | 12 | 0 |
| State prediction | [P01](state_prediction/P01/metrics.json) | 4 | 12 | 1 |
| State prediction | [P02](state_prediction/P02/metrics.json) | 9 | 12 | 0 |
| State prediction | [P03](state_prediction/P03/metrics.json) | 3 | 12 | 2 |
| State prediction | [P04](state_prediction/P04/metrics.json) | 4 | 12 | 0 |
| State prediction | [P05](state_prediction/P05/metrics.json) | 5 | 12 | 0 |
| State prediction | [P06](state_prediction/P06/metrics.json) | 10 | 12 | 0 |
| State prediction | [P07](state_prediction/P07/metrics.json) | 4 | 12 | 0 |
| State prediction | [P08](state_prediction/P08/metrics.json) | 3 | 12 | 0 |
| State prediction | [P10](state_prediction/P10/metrics.json) | 7 | 12 | 0 |
| State prediction | [P11](state_prediction/P11/metrics.json) | 6 | 12 | 0 |
| State prediction | [Q01](state_prediction/Q01/metrics.json) | 7 | 12 | 0 |
| State prediction | [Q02](state_prediction/Q02/metrics.json) | 2 | 12 | 1 |
| State prediction | [Q04](state_prediction/Q04/metrics.json) | 0 | 12 | 3 |
| State prediction | [Q05](state_prediction/Q05/metrics.json) | 0 | 12 | 0 |
| State prediction | [Q06](state_prediction/Q06/metrics.json) | 0 | 12 | 0 |
| State prediction | [Q07](state_prediction/Q07/metrics.json) | 0 | 12 | 0 |
| State prediction | [Q08](state_prediction/Q08/metrics.json) | 0 | 12 | 1 |
| State prediction | [Q09](state_prediction/Q09/metrics.json) | 0 | 12 | 2 |
| State prediction | [Q10](state_prediction/Q10/metrics.json) | 0 | 12 | 1 |
| State prediction | [Q11](state_prediction/Q11/metrics.json) | 0 | 12 | 1 |
| State prediction | [Q12](state_prediction/Q12/metrics.json) | 0 | 12 | 0 |
| State prediction | [R01](state_prediction/R01/metrics.json) | 0 | 12 | 0 |
| State prediction | [R02](state_prediction/R02/metrics.json) | 0 | 12 | 0 |
| State prediction | [R04](state_prediction/R04/metrics.json) | 0 | 12 | 0 |
| State prediction | [R05](state_prediction/R05/metrics.json) | 0 | 12 | 0 |
| State prediction | [R06](state_prediction/R06/metrics.json) | 2 | 12 | 0 |
| State prediction | [R07](state_prediction/R07/metrics.json) | 3 | 12 | 0 |
| State prediction | [R08](state_prediction/R08/metrics.json) | 0 | 12 | 0 |
| State prediction | [R09](state_prediction/R09/metrics.json) | 4 | 12 | 2 |
| State prediction | [R10](state_prediction/R10/metrics.json) | 0 | 12 | 2 |
| State prediction | [R11](state_prediction/R11/metrics.json) | 0 | 12 | 0 |
| State prediction | [R12](state_prediction/R12/metrics.json) | 1 | 12 | 1 |
| State prediction | [TK01](state_prediction/TK01/metrics.json) | 8 | 12 | 0 |
| State prediction | [TK02](state_prediction/TK02/metrics.json) | 8 | 12 | 0 |
| State prediction | [TK03](state_prediction/TK03/metrics.json) | 5 | 12 | 1 |
| State prediction | [TK04](state_prediction/TK04/metrics.json) | 4 | 12 | 0 |
| State prediction | [TK05](state_prediction/TK05/metrics.json) | 8 | 12 | 0 |
| State prediction | [TK06](state_prediction/TK06/metrics.json) | 6 | 12 | 0 |
| State prediction | [TK07](state_prediction/TK07/metrics.json) | 9 | 12 | 0 |
| State prediction | [TK08](state_prediction/TK08/metrics.json) | 6 | 12 | 0 |
| State prediction | [TK09](state_prediction/TK09/metrics.json) | 10 | 12 | 0 |
| State prediction | [TK10](state_prediction/TK10/metrics.json) | 7 | 12 | 0 |
| State prediction | [TK11](state_prediction/TK11/metrics.json) | 10 | 12 | 0 |
| State prediction | [TK12](state_prediction/TK12/metrics.json) | 8 | 12 | 0 |

[All batches](../../README.md) · [Checksums](SHA256SUMS)
