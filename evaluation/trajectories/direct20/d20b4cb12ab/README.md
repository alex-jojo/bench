# Direct20 with Qwen3-4B

Qwen3-4B answered **481 of 2,304 held-out cases correctly (20.88%)** in the Direct20 evaluation completed on December 31, 2026. The solver received 20 training histories from the same instance in its opening messages. It used no generated skill. Each of the 192 instances contributed 12 held-out cases.

Download the results by [environment](environment-results.csv), [instance](instance-results.csv) or [case](case-results.csv). The [JSON summary](summary.json) includes the settings, counts and source run for each instance.

## Accuracy by family

| Family | Instances | Correct | Scored | Planned | Accuracy |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Boolean](boolean/) | 48 | 120 | 576 | 576 | 20.83% |
| [Multi-select](multi_select/) | 48 | 84 | 576 | 576 | 14.58% |
| [Dependency](dependency/) | 48 | 130 | 576 | 576 | 22.57% |
| [State prediction](state_prediction/) | 48 | 147 | 576 | 576 | 25.52% |
| **Overall** | 192 | 481 | 2,304 | 2,304 | 20.88% |

## Accuracy by environment

Each environment has 144 cases. Select an instance number to open its scoring report. Use the family and instance together to distinguish Grouped ledger from Rail junction, which both use the code R.

| Family | Environment | Correct | Accuracy | Instance reports |
| --- | --- | ---: | ---: | --- |
| Boolean | Email priority (MX) | 17 / 144 | 11.81% | [01](boolean/MX01/metrics.json) [02](boolean/MX02/metrics.json) [03](boolean/MX03/metrics.json) [04](boolean/MX04/metrics.json) [05](boolean/MX05/metrics.json) [06](boolean/MX06/metrics.json) [07](boolean/MX07/metrics.json) [08](boolean/MX08/metrics.json) [09](boolean/MX09/metrics.json) [10](boolean/MX10/metrics.json) [11](boolean/MX11/metrics.json) [12](boolean/MX12/metrics.json) |
| Boolean | Checkout promotions (OD) | 39 / 144 | 27.08% | [01](boolean/OD01/metrics.json) [02](boolean/OD02/metrics.json) [03](boolean/OD03/metrics.json) [04](boolean/OD04/metrics.json) [05](boolean/OD05/metrics.json) [06](boolean/OD06/metrics.json) [07](boolean/OD07/metrics.json) [08](boolean/OD08/metrics.json) [09](boolean/OD09/metrics.json) [10](boolean/OD10/metrics.json) [11](boolean/OD11/metrics.json) [12](boolean/OD12/metrics.json) |
| Boolean | Code review routing (CO) | 30 / 144 | 20.83% | [01](boolean/CO01/metrics.json) [02](boolean/CO02/metrics.json) [03](boolean/CO03/metrics.json) [04](boolean/CO04/metrics.json) [05](boolean/CO05/metrics.json) [06](boolean/CO06/metrics.json) [07](boolean/CO07/metrics.json) [08](boolean/CO08/metrics.json) [09](boolean/CO09/metrics.json) [10](boolean/CO10/metrics.json) [11](boolean/CO11/metrics.json) [12](boolean/CO12/metrics.json) |
| Boolean | Hotel booking (HT) | 34 / 144 | 23.61% | [01](boolean/HT01/metrics.json) [02](boolean/HT02/metrics.json) [03](boolean/HT03/metrics.json) [04](boolean/HT04/metrics.json) [05](boolean/HT05/metrics.json) [06](boolean/HT06/metrics.json) [07](boolean/HT07/metrics.json) [08](boolean/HT08/metrics.json) [09](boolean/HT09/metrics.json) [10](boolean/HT10/metrics.json) [11](boolean/HT11/metrics.json) [12](boolean/HT12/metrics.json) |
| Multi-select | Gift-box packing (GB) | 28 / 144 | 19.44% | [01](multi_select/GB01/metrics.json) [02](multi_select/GB02/metrics.json) [03](multi_select/GB03/metrics.json) [04](multi_select/GB04/metrics.json) [05](multi_select/GB05/metrics.json) [06](multi_select/GB06/metrics.json) [07](multi_select/GB07/metrics.json) [08](multi_select/GB08/metrics.json) [09](multi_select/GB09/metrics.json) [10](multi_select/GB10/metrics.json) [11](multi_select/GB11/metrics.json) [12](multi_select/GB12/metrics.json) |
| Multi-select | Supplier review (PR) | 5 / 144 | 3.47% | [01](multi_select/PR01/metrics.json) [02](multi_select/PR02/metrics.json) [03](multi_select/PR03/metrics.json) [04](multi_select/PR04/metrics.json) [05](multi_select/PR05/metrics.json) [06](multi_select/PR06/metrics.json) [07](multi_select/PR07/metrics.json) [08](multi_select/PR08/metrics.json) [09](multi_select/PR09/metrics.json) [10](multi_select/PR10/metrics.json) [11](multi_select/PR11/metrics.json) [12](multi_select/PR12/metrics.json) |
| Multi-select | Meeting rooms (MR) | 50 / 144 | 34.72% | [01](multi_select/MR01/metrics.json) [02](multi_select/MR02/metrics.json) [03](multi_select/MR03/metrics.json) [04](multi_select/MR04/metrics.json) [05](multi_select/MR05/metrics.json) [06](multi_select/MR06/metrics.json) [07](multi_select/MR07/metrics.json) [08](multi_select/MR08/metrics.json) [09](multi_select/MR09/metrics.json) [10](multi_select/MR10/metrics.json) [11](multi_select/MR11/metrics.json) [12](multi_select/MR12/metrics.json) |
| Multi-select | Onboarding letters (OL) | 1 / 144 | 0.69% | [01](multi_select/OL01/metrics.json) [02](multi_select/OL02/metrics.json) [03](multi_select/OL03/metrics.json) [04](multi_select/OL04/metrics.json) [05](multi_select/OL05/metrics.json) [06](multi_select/OL06/metrics.json) [07](multi_select/OL07/metrics.json) [08](multi_select/OL08/metrics.json) [09](multi_select/OL09/metrics.json) [10](multi_select/OL10/metrics.json) [11](multi_select/OL11/metrics.json) [12](multi_select/OL12/metrics.json) |
| Dependency | Workshop (W) | 29 / 144 | 20.14% | [01](dependency/W01/metrics.json) [02](dependency/W02/metrics.json) [03](dependency/W03/metrics.json) [04](dependency/W04/metrics.json) [05](dependency/W05/metrics.json) [06](dependency/W06/metrics.json) [07](dependency/W07/metrics.json) [08](dependency/W08/metrics.json) [09](dependency/W09/metrics.json) [10](dependency/W10/metrics.json) [11](dependency/W11/metrics.json) [12](dependency/W12/metrics.json) |
| Dependency | Grouped ledger (R) | 19 / 144 | 13.19% | [01](dependency/R01/metrics.json) [02](dependency/R02/metrics.json) [03](dependency/R03/metrics.json) [04](dependency/R04/metrics.json) [05](dependency/R05/metrics.json) [06](dependency/R06/metrics.json) [07](dependency/R07/metrics.json) [08](dependency/R08/metrics.json) [09](dependency/R09/metrics.json) [10](dependency/R10/metrics.json) [11](dependency/R11/metrics.json) [12](dependency/R12/metrics.json) |
| Dependency | Component upgrade (CU) | 38 / 144 | 26.39% | [01](dependency/CU01/metrics.json) [02](dependency/CU02/metrics.json) [03](dependency/CU03/metrics.json) [04](dependency/CU04/metrics.json) [05](dependency/CU05/metrics.json) [06](dependency/CU06/metrics.json) [07](dependency/CU07/metrics.json) [08](dependency/CU08/metrics.json) [09](dependency/CU09/metrics.json) [10](dependency/CU10/metrics.json) [11](dependency/CU11/metrics.json) [12](dependency/CU12/metrics.json) |
| Dependency | Floor plan (FP) | 44 / 144 | 30.56% | [01](dependency/FP01/metrics.json) [02](dependency/FP02/metrics.json) [03](dependency/FP03/metrics.json) [04](dependency/FP04/metrics.json) [05](dependency/FP05/metrics.json) [06](dependency/FP06/metrics.json) [07](dependency/FP07/metrics.json) [08](dependency/FP08/metrics.json) [09](dependency/FP09/metrics.json) [10](dependency/FP10/metrics.json) [11](dependency/FP11/metrics.json) [12](dependency/FP12/metrics.json) |
| State prediction | Board (P) | 35 / 144 | 24.31% | [01](state_prediction/P01/metrics.json) [02](state_prediction/P02/metrics.json) [03](state_prediction/P03/metrics.json) [04](state_prediction/P04/metrics.json) [05](state_prediction/P05/metrics.json) [06](state_prediction/P06/metrics.json) [07](state_prediction/P07/metrics.json) [08](state_prediction/P08/metrics.json) [09](state_prediction/P09/metrics.json) [10](state_prediction/P10/metrics.json) [11](state_prediction/P11/metrics.json) [12](state_prediction/P12/metrics.json) |
| State prediction | Tank (TK) | 96 / 144 | 66.67% | [01](state_prediction/TK01/metrics.json) [02](state_prediction/TK02/metrics.json) [03](state_prediction/TK03/metrics.json) [04](state_prediction/TK04/metrics.json) [05](state_prediction/TK05/metrics.json) [06](state_prediction/TK06/metrics.json) [07](state_prediction/TK07/metrics.json) [08](state_prediction/TK08/metrics.json) [09](state_prediction/TK09/metrics.json) [10](state_prediction/TK10/metrics.json) [11](state_prediction/TK11/metrics.json) [12](state_prediction/TK12/metrics.json) |
| State prediction | Queue editor (Q) | 13 / 144 | 9.03% | [01](state_prediction/Q01/metrics.json) [02](state_prediction/Q02/metrics.json) [03](state_prediction/Q03/metrics.json) [04](state_prediction/Q04/metrics.json) [05](state_prediction/Q05/metrics.json) [06](state_prediction/Q06/metrics.json) [07](state_prediction/Q07/metrics.json) [08](state_prediction/Q08/metrics.json) [09](state_prediction/Q09/metrics.json) [10](state_prediction/Q10/metrics.json) [11](state_prediction/Q11/metrics.json) [12](state_prediction/Q12/metrics.json) |
| State prediction | Rail junction (R) | 3 / 144 | 2.08% | [01](state_prediction/R01/metrics.json) [02](state_prediction/R02/metrics.json) [03](state_prediction/R03/metrics.json) [04](state_prediction/R04/metrics.json) [05](state_prediction/R05/metrics.json) [06](state_prediction/R06/metrics.json) [07](state_prediction/R07/metrics.json) [08](state_prediction/R08/metrics.json) [09](state_prediction/R09/metrics.json) [10](state_prediction/R10/metrics.json) [11](state_prediction/R11/metrics.json) [12](state_prediction/R12/metrics.json) |

## Protocol and scoring

Qwen3-4B used temperature 0 with thinking enabled, a 32,768-token context window and an 8,192-token generation limit per turn. The evaluator hid grading feedback during inference. Multi-select used interactive legal-action decoding (`multi-select-legal-action-v1`). Onboarding letters used the OL v1 `add_section` profile. The other families used `single-chat-thinking-v1`.

Each case counts once. Accuracy is the fraction of cases for which the native grader recorded `success` as true. The release includes all 1,823 unsuccessful cases. The evaluator recorded 323 format errors across 321 cases.

## Inspect a case

Start with [PR01's scoring report](multi_select/PR01/metrics.json). The [episode for Q01](multi_select/PR01/cases/Q01/episode.json) contains the opening messages, ordered actions and final grade. The [native trajectory](multi_select/PR01/cases/Q01/trajectory.json) shows the same interaction in the multi-select environment's format. These 576 additional files describe cases already included in the 2,304 episodes.

The CSV paths are relative to this directory. Use `family`, `instance` and `case` to identify each result. The public files retain the training histories shown to the solver and omit held-out answer keys, author-only transitions, service endpoints and raw inference logs.

## Coverage and verification

All cases come from run `direct20-4b-t0-154-d20b4cb12ab` on server 154. Each opening message sequence matched its SHA-256 digest from the preflight check. The [summary](summary.json) records SHA-256 digests for the plan, case roster, scoring receipt, controller and each instance's training histories.

Each episode's result matches the corresponding entry in its instance report. Summing the case results reproduces the original scoring receipt and all four family totals. The case identifiers and answer protocols match the [Direct control](../../direct/9b71af2c7d/case-results.csv).

Run `sha256sum -c SHA256SUMS` in this directory to verify the [checksums](SHA256SUMS) for the reports, indexes and trajectories.
