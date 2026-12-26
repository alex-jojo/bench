# SkillState skills from Qwen3-8B

Browse the [192 frozen L2 skills](L2/README.md) by family and instance. The [L2 coverage record](L2/coverage.json) identifies the L1 inputs used for each skill, including the three sets regenerated on December 19 and the 12 Floor Plan sets regenerated on December 25–26.

## L1 cards

Qwen3-8B used 20 public training histories per instance across 16 environments. The [draft prompts](../../../algorithm/skillstate/README.md#predict-cross-prompts) match revision `e592fb9b`. Each of the 192 selected sets matches the L1 input checksum of its frozen L2 skill.

On December 18, 2026, we added 14 verified selections and seven missing draft sets. On December 19, the writer regenerated both L1 stages and L2 for component upgrade CU07, board P01 and rail junction R01 at revision `a0a3b7bc`. The new CU07 draft replaces the earlier draft. Revision `8803b996` regenerated the FP01–FP12 drafts, Predict Cross selections and L2 libraries using training histories with process feedback. Per-instance sample times take precedence over the original source sample times.

| Family | Planned | Draft sets | Selected sets | Draft cards | Selected cards | Passed | Unresolved |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Boolean | 48 | 48 | 48 | 350 | 350 | 3 | 347 |
| Dependency | 48 | 48 | 48 | 690 | 690 | 335 | 355 |
| State prediction | 48 | 48 | 48 | 675 | 675 | 192 | 483 |
| Multi-select | 48 | 48 | 48 | 582 | 582 | 264 | 318 |
| Total | 192 | 192 | 192 | 2297 | 2297 | 794 | 1503 |

## Reading the snapshot

- [L1](L1/) contains every complete set of initial drafts. [L1-verified](L1-verified/) contains the selections from completed Predict Cross checks. A selected card can still be unresolved. See the selected manifest for its round and outcome.
- Each instance directory includes the original `skills.json` and `manifest.json` plus a readable `L1_LIBRARY.md`. The Markdown previews normalize spacing and use backslashes for hard line breaks. Use the JSON for exact text. Attempt and review paths refer to the original run. The L1 snapshot omits request logs, individual reports and held-out evaluations.
- [Coverage](coverage.json) records the source revision, sample time and writer status for every planned instance. For retries, both stages come from the same attempt. The source records identify the original runs and the December 19 and December 25–26 reruns.
- [SHA256SUMS](SHA256SUMS) covers all other files in this directory. Run `sha256sum -c SHA256SUMS` here to verify the snapshot.

## Finding and reusing a set

Open a link below to read the cards. For programmatic reuse, give the [writer](../../../algorithm/skillstate/llm_replay/synthesize_skills.py) the family directory as `--l1-root` and use matching public training buckets. For example, the selected GB01 cards live under `--l1-root "skills/8b skill/skillstate/L1-verified/multi_select"`. The two R prefixes belong to different families.

### Boolean

Draft prompt version `boolean_correct_predict_text_v3`.

| Instance | Draft | Selected | Passed / checked | Status at collection |
| --- | --- | --- | ---: | --- |
| CO01 | [7 cards](L1/boolean/CO01/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/CO01/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| CO02 | [6 cards](L1/boolean/CO02/L1_LIBRARY.md) | [6 cards](L1-verified/boolean/CO02/L1_LIBRARY.md) | 0 / 6 | Selection complete |
| CO03 | [8 cards](L1/boolean/CO03/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/CO03/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| CO04 | [7 cards](L1/boolean/CO04/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/CO04/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| CO05 | [8 cards](L1/boolean/CO05/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/CO05/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| CO06 | [7 cards](L1/boolean/CO06/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/CO06/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| CO07 | [7 cards](L1/boolean/CO07/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/CO07/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| CO08 | [7 cards](L1/boolean/CO08/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/CO08/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| CO09 | [8 cards](L1/boolean/CO09/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/CO09/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| CO10 | [8 cards](L1/boolean/CO10/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/CO10/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| CO11 | [8 cards](L1/boolean/CO11/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/CO11/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| CO12 | [8 cards](L1/boolean/CO12/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/CO12/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| HT01 | [6 cards](L1/boolean/HT01/L1_LIBRARY.md) | [6 cards](L1-verified/boolean/HT01/L1_LIBRARY.md) | 0 / 6 | Selection complete |
| HT02 | [6 cards](L1/boolean/HT02/L1_LIBRARY.md) | [6 cards](L1-verified/boolean/HT02/L1_LIBRARY.md) | 0 / 6 | Selection complete |
| HT03 | [8 cards](L1/boolean/HT03/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/HT03/L1_LIBRARY.md) | 1 / 8 | Selection complete |
| HT04 | [7 cards](L1/boolean/HT04/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/HT04/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| HT05 | [7 cards](L1/boolean/HT05/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/HT05/L1_LIBRARY.md) | 1 / 7 | Selection complete |
| HT06 | [8 cards](L1/boolean/HT06/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/HT06/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| HT07 | [8 cards](L1/boolean/HT07/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/HT07/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| HT08 | [7 cards](L1/boolean/HT08/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/HT08/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| HT09 | [7 cards](L1/boolean/HT09/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/HT09/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| HT10 | [7 cards](L1/boolean/HT10/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/HT10/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| HT11 | [6 cards](L1/boolean/HT11/L1_LIBRARY.md) | [6 cards](L1-verified/boolean/HT11/L1_LIBRARY.md) | 0 / 6 | Selection complete |
| HT12 | [7 cards](L1/boolean/HT12/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/HT12/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| MX01 | [7 cards](L1/boolean/MX01/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/MX01/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| MX02 | [7 cards](L1/boolean/MX02/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/MX02/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| MX03 | [8 cards](L1/boolean/MX03/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/MX03/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| MX04 | [8 cards](L1/boolean/MX04/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/MX04/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| MX05 | [8 cards](L1/boolean/MX05/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/MX05/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| MX06 | [8 cards](L1/boolean/MX06/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/MX06/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| MX07 | [7 cards](L1/boolean/MX07/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/MX07/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| MX08 | [7 cards](L1/boolean/MX08/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/MX08/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| MX09 | [7 cards](L1/boolean/MX09/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/MX09/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| MX10 | [8 cards](L1/boolean/MX10/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/MX10/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| MX11 | [8 cards](L1/boolean/MX11/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/MX11/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| MX12 | [8 cards](L1/boolean/MX12/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/MX12/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| OD01 | [7 cards](L1/boolean/OD01/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/OD01/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| OD02 | [8 cards](L1/boolean/OD02/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/OD02/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| OD03 | [8 cards](L1/boolean/OD03/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/OD03/L1_LIBRARY.md) | 1 / 8 | Selection complete |
| OD04 | [8 cards](L1/boolean/OD04/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/OD04/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| OD05 | [8 cards](L1/boolean/OD05/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/OD05/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| OD06 | [7 cards](L1/boolean/OD06/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/OD06/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| OD07 | [8 cards](L1/boolean/OD07/L1_LIBRARY.md) | [8 cards](L1-verified/boolean/OD07/L1_LIBRARY.md) | 0 / 8 | Selection complete |
| OD08 | [7 cards](L1/boolean/OD08/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/OD08/L1_LIBRARY.md) | 0 / 7 | Selection complete |
| OD09 | [6 cards](L1/boolean/OD09/L1_LIBRARY.md) | [6 cards](L1-verified/boolean/OD09/L1_LIBRARY.md) | 0 / 6 | Selection complete |
| OD10 | [6 cards](L1/boolean/OD10/L1_LIBRARY.md) | [6 cards](L1-verified/boolean/OD10/L1_LIBRARY.md) | 0 / 6 | Selection complete |
| OD11 | [6 cards](L1/boolean/OD11/L1_LIBRARY.md) | [6 cards](L1-verified/boolean/OD11/L1_LIBRARY.md) | 0 / 6 | Selection complete |
| OD12 | [7 cards](L1/boolean/OD12/L1_LIBRARY.md) | [7 cards](L1-verified/boolean/OD12/L1_LIBRARY.md) | 0 / 7 | Selection complete |

### Dependency

Draft prompt version `dependency_inventory_predict_v3`.

| Instance | Draft | Selected | Passed / checked | Status at collection |
| --- | --- | --- | ---: | --- |
| CU01 | [15 cards](L1/dependency/CU01/L1_LIBRARY.md) | [15 cards](L1-verified/dependency/CU01/L1_LIBRARY.md) | 8 / 15 | Selection complete |
| CU02 | [16 cards](L1/dependency/CU02/L1_LIBRARY.md) | [16 cards](L1-verified/dependency/CU02/L1_LIBRARY.md) | 10 / 16 | Selection complete |
| CU03 | [15 cards](L1/dependency/CU03/L1_LIBRARY.md) | [15 cards](L1-verified/dependency/CU03/L1_LIBRARY.md) | 9 / 15 | Selection complete |
| CU04 | [16 cards](L1/dependency/CU04/L1_LIBRARY.md) | [16 cards](L1-verified/dependency/CU04/L1_LIBRARY.md) | 10 / 16 | Selection complete |
| CU05 | [15 cards](L1/dependency/CU05/L1_LIBRARY.md) | [15 cards](L1-verified/dependency/CU05/L1_LIBRARY.md) | 8 / 15 | Selection complete |
| CU06 | [16 cards](L1/dependency/CU06/L1_LIBRARY.md) | [16 cards](L1-verified/dependency/CU06/L1_LIBRARY.md) | 7 / 16 | Selection complete |
| CU07 | [16 cards](L1/dependency/CU07/L1_LIBRARY.md) | [16 cards](L1-verified/dependency/CU07/L1_LIBRARY.md) | 10 / 16 | Selection complete |
| CU08 | [17 cards](L1/dependency/CU08/L1_LIBRARY.md) | [17 cards](L1-verified/dependency/CU08/L1_LIBRARY.md) | 5 / 17 | Selection complete |
| CU09 | [17 cards](L1/dependency/CU09/L1_LIBRARY.md) | [17 cards](L1-verified/dependency/CU09/L1_LIBRARY.md) | 10 / 17 | Selection complete |
| CU10 | [16 cards](L1/dependency/CU10/L1_LIBRARY.md) | [16 cards](L1-verified/dependency/CU10/L1_LIBRARY.md) | 7 / 16 | Selection complete |
| CU11 | [16 cards](L1/dependency/CU11/L1_LIBRARY.md) | [16 cards](L1-verified/dependency/CU11/L1_LIBRARY.md) | 9 / 16 | Selection complete |
| CU12 | [16 cards](L1/dependency/CU12/L1_LIBRARY.md) | [16 cards](L1-verified/dependency/CU12/L1_LIBRARY.md) | 7 / 16 | Selection complete |
| FP01 | [12 cards](L1/dependency/FP01/L1_LIBRARY.md) | [12 cards](L1-verified/dependency/FP01/L1_LIBRARY.md) | 11 / 12 | Selection complete |
| FP02 | [11 cards](L1/dependency/FP02/L1_LIBRARY.md) | [11 cards](L1-verified/dependency/FP02/L1_LIBRARY.md) | 11 / 11 | Selection complete |
| FP03 | [13 cards](L1/dependency/FP03/L1_LIBRARY.md) | [13 cards](L1-verified/dependency/FP03/L1_LIBRARY.md) | 12 / 13 | Selection complete |
| FP04 | [12 cards](L1/dependency/FP04/L1_LIBRARY.md) | [12 cards](L1-verified/dependency/FP04/L1_LIBRARY.md) | 9 / 12 | Selection complete |
| FP05 | [13 cards](L1/dependency/FP05/L1_LIBRARY.md) | [13 cards](L1-verified/dependency/FP05/L1_LIBRARY.md) | 11 / 13 | Selection complete |
| FP06 | [12 cards](L1/dependency/FP06/L1_LIBRARY.md) | [12 cards](L1-verified/dependency/FP06/L1_LIBRARY.md) | 10 / 12 | Selection complete |
| FP07 | [14 cards](L1/dependency/FP07/L1_LIBRARY.md) | [14 cards](L1-verified/dependency/FP07/L1_LIBRARY.md) | 10 / 14 | Selection complete |
| FP08 | [13 cards](L1/dependency/FP08/L1_LIBRARY.md) | [13 cards](L1-verified/dependency/FP08/L1_LIBRARY.md) | 8 / 13 | Selection complete |
| FP09 | [13 cards](L1/dependency/FP09/L1_LIBRARY.md) | [13 cards](L1-verified/dependency/FP09/L1_LIBRARY.md) | 11 / 13 | Selection complete |
| FP10 | [12 cards](L1/dependency/FP10/L1_LIBRARY.md) | [12 cards](L1-verified/dependency/FP10/L1_LIBRARY.md) | 8 / 12 | Selection complete |
| FP11 | [14 cards](L1/dependency/FP11/L1_LIBRARY.md) | [14 cards](L1-verified/dependency/FP11/L1_LIBRARY.md) | 12 / 14 | Selection complete |
| FP12 | [13 cards](L1/dependency/FP12/L1_LIBRARY.md) | [13 cards](L1-verified/dependency/FP12/L1_LIBRARY.md) | 10 / 13 | Selection complete |
| R01 | [11 cards](L1/dependency/R01/L1_LIBRARY.md) | [11 cards](L1-verified/dependency/R01/L1_LIBRARY.md) | 3 / 11 | Selection complete |
| R02 | [11 cards](L1/dependency/R02/L1_LIBRARY.md) | [11 cards](L1-verified/dependency/R02/L1_LIBRARY.md) | 3 / 11 | Selection complete |
| R03 | [11 cards](L1/dependency/R03/L1_LIBRARY.md) | [11 cards](L1-verified/dependency/R03/L1_LIBRARY.md) | 4 / 11 | Selection complete |
| R04 | [11 cards](L1/dependency/R04/L1_LIBRARY.md) | [11 cards](L1-verified/dependency/R04/L1_LIBRARY.md) | 2 / 11 | Selection complete |
| R05 | [11 cards](L1/dependency/R05/L1_LIBRARY.md) | [11 cards](L1-verified/dependency/R05/L1_LIBRARY.md) | 4 / 11 | Selection complete |
| R06 | [11 cards](L1/dependency/R06/L1_LIBRARY.md) | [11 cards](L1-verified/dependency/R06/L1_LIBRARY.md) | 4 / 11 | Selection complete |
| R07 | [11 cards](L1/dependency/R07/L1_LIBRARY.md) | [11 cards](L1-verified/dependency/R07/L1_LIBRARY.md) | 3 / 11 | Selection complete |
| R08 | [11 cards](L1/dependency/R08/L1_LIBRARY.md) | [11 cards](L1-verified/dependency/R08/L1_LIBRARY.md) | 4 / 11 | Selection complete |
| R09 | [11 cards](L1/dependency/R09/L1_LIBRARY.md) | [11 cards](L1-verified/dependency/R09/L1_LIBRARY.md) | 2 / 11 | Selection complete |
| R10 | [11 cards](L1/dependency/R10/L1_LIBRARY.md) | [11 cards](L1-verified/dependency/R10/L1_LIBRARY.md) | 4 / 11 | Selection complete |
| R11 | [11 cards](L1/dependency/R11/L1_LIBRARY.md) | [11 cards](L1-verified/dependency/R11/L1_LIBRARY.md) | 3 / 11 | Selection complete |
| R12 | [11 cards](L1/dependency/R12/L1_LIBRARY.md) | [11 cards](L1-verified/dependency/R12/L1_LIBRARY.md) | 3 / 11 | Selection complete |
| W01 | [17 cards](L1/dependency/W01/L1_LIBRARY.md) | [17 cards](L1-verified/dependency/W01/L1_LIBRARY.md) | 7 / 17 | Selection complete |
| W02 | [17 cards](L1/dependency/W02/L1_LIBRARY.md) | [17 cards](L1-verified/dependency/W02/L1_LIBRARY.md) | 5 / 17 | Selection complete |
| W03 | [17 cards](L1/dependency/W03/L1_LIBRARY.md) | [17 cards](L1-verified/dependency/W03/L1_LIBRARY.md) | 8 / 17 | Selection complete |
| W04 | [18 cards](L1/dependency/W04/L1_LIBRARY.md) | [18 cards](L1-verified/dependency/W04/L1_LIBRARY.md) | 7 / 18 | Selection complete |
| W05 | [18 cards](L1/dependency/W05/L1_LIBRARY.md) | [18 cards](L1-verified/dependency/W05/L1_LIBRARY.md) | 8 / 18 | Selection complete |
| W06 | [18 cards](L1/dependency/W06/L1_LIBRARY.md) | [18 cards](L1-verified/dependency/W06/L1_LIBRARY.md) | 4 / 18 | Selection complete |
| W07 | [18 cards](L1/dependency/W07/L1_LIBRARY.md) | [18 cards](L1-verified/dependency/W07/L1_LIBRARY.md) | 4 / 18 | Selection complete |
| W08 | [19 cards](L1/dependency/W08/L1_LIBRARY.md) | [19 cards](L1-verified/dependency/W08/L1_LIBRARY.md) | 7 / 19 | Selection complete |
| W09 | [18 cards](L1/dependency/W09/L1_LIBRARY.md) | [18 cards](L1-verified/dependency/W09/L1_LIBRARY.md) | 6 / 18 | Selection complete |
| W10 | [18 cards](L1/dependency/W10/L1_LIBRARY.md) | [18 cards](L1-verified/dependency/W10/L1_LIBRARY.md) | 7 / 18 | Selection complete |
| W11 | [19 cards](L1/dependency/W11/L1_LIBRARY.md) | [19 cards](L1-verified/dependency/W11/L1_LIBRARY.md) | 6 / 19 | Selection complete |
| W12 | [18 cards](L1/dependency/W12/L1_LIBRARY.md) | [18 cards](L1-verified/dependency/W12/L1_LIBRARY.md) | 4 / 18 | Selection complete |

### State prediction

Draft prompt version `state_transition_predict_v4`.

| Instance | Draft | Selected | Passed / checked | Status at collection |
| --- | --- | --- | ---: | --- |
| P01 | [22 cards](L1/state_prediction/P01/L1_LIBRARY.md) | [22 cards](L1-verified/state_prediction/P01/L1_LIBRARY.md) | 13 / 22 | Selection complete |
| P02 | [22 cards](L1/state_prediction/P02/L1_LIBRARY.md) | [22 cards](L1-verified/state_prediction/P02/L1_LIBRARY.md) | 14 / 22 | Selection complete |
| P03 | [26 cards](L1/state_prediction/P03/L1_LIBRARY.md) | [26 cards](L1-verified/state_prediction/P03/L1_LIBRARY.md) | 14 / 26 | Selection complete |
| P04 | [25 cards](L1/state_prediction/P04/L1_LIBRARY.md) | [25 cards](L1-verified/state_prediction/P04/L1_LIBRARY.md) | 13 / 25 | Selection complete |
| P05 | [26 cards](L1/state_prediction/P05/L1_LIBRARY.md) | [26 cards](L1-verified/state_prediction/P05/L1_LIBRARY.md) | 22 / 26 | Selection complete |
| P06 | [29 cards](L1/state_prediction/P06/L1_LIBRARY.md) | [29 cards](L1-verified/state_prediction/P06/L1_LIBRARY.md) | 19 / 29 | Selection complete |
| P07 | [25 cards](L1/state_prediction/P07/L1_LIBRARY.md) | [25 cards](L1-verified/state_prediction/P07/L1_LIBRARY.md) | 13 / 25 | Selection complete |
| P08 | [26 cards](L1/state_prediction/P08/L1_LIBRARY.md) | [26 cards](L1-verified/state_prediction/P08/L1_LIBRARY.md) | 11 / 26 | Selection complete |
| P09 | [34 cards](L1/state_prediction/P09/L1_LIBRARY.md) | [34 cards](L1-verified/state_prediction/P09/L1_LIBRARY.md) | 11 / 34 | Selection complete |
| P10 | [25 cards](L1/state_prediction/P10/L1_LIBRARY.md) | [25 cards](L1-verified/state_prediction/P10/L1_LIBRARY.md) | 11 / 25 | Selection complete |
| P11 | [25 cards](L1/state_prediction/P11/L1_LIBRARY.md) | [25 cards](L1-verified/state_prediction/P11/L1_LIBRARY.md) | 14 / 25 | Selection complete |
| P12 | [30 cards](L1/state_prediction/P12/L1_LIBRARY.md) | [30 cards](L1-verified/state_prediction/P12/L1_LIBRARY.md) | 11 / 30 | Selection complete |
| Q01 | [23 cards](L1/state_prediction/Q01/L1_LIBRARY.md) | [23 cards](L1-verified/state_prediction/Q01/L1_LIBRARY.md) | 1 / 23 | Selection complete |
| Q02 | [9 cards](L1/state_prediction/Q02/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/Q02/L1_LIBRARY.md) | 3 / 9 | Selection complete |
| Q03 | [9 cards](L1/state_prediction/Q03/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/Q03/L1_LIBRARY.md) | 4 / 9 | Selection complete |
| Q04 | [9 cards](L1/state_prediction/Q04/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/Q04/L1_LIBRARY.md) | 2 / 9 | Selection complete |
| Q05 | [9 cards](L1/state_prediction/Q05/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/Q05/L1_LIBRARY.md) | 0 / 9 | Selection complete |
| Q06 | [9 cards](L1/state_prediction/Q06/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/Q06/L1_LIBRARY.md) | 1 / 9 | Selection complete |
| Q07 | [9 cards](L1/state_prediction/Q07/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/Q07/L1_LIBRARY.md) | 1 / 9 | Selection complete |
| Q08 | [9 cards](L1/state_prediction/Q08/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/Q08/L1_LIBRARY.md) | 1 / 9 | Selection complete |
| Q09 | [9 cards](L1/state_prediction/Q09/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/Q09/L1_LIBRARY.md) | 0 / 9 | Selection complete |
| Q10 | [9 cards](L1/state_prediction/Q10/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/Q10/L1_LIBRARY.md) | 0 / 9 | Selection complete |
| Q11 | [9 cards](L1/state_prediction/Q11/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/Q11/L1_LIBRARY.md) | 3 / 9 | Selection complete |
| Q12 | [9 cards](L1/state_prediction/Q12/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/Q12/L1_LIBRARY.md) | 1 / 9 | Selection complete |
| R01 | [9 cards](L1/state_prediction/R01/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/R01/L1_LIBRARY.md) | 0 / 9 | Selection complete |
| R02 | [9 cards](L1/state_prediction/R02/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/R02/L1_LIBRARY.md) | 0 / 9 | Selection complete |
| R03 | [9 cards](L1/state_prediction/R03/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/R03/L1_LIBRARY.md) | 0 / 9 | Selection complete |
| R04 | [9 cards](L1/state_prediction/R04/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/R04/L1_LIBRARY.md) | 1 / 9 | Selection complete |
| R05 | [9 cards](L1/state_prediction/R05/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/R05/L1_LIBRARY.md) | 1 / 9 | Selection complete |
| R06 | [9 cards](L1/state_prediction/R06/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/R06/L1_LIBRARY.md) | 0 / 9 | Selection complete |
| R07 | [9 cards](L1/state_prediction/R07/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/R07/L1_LIBRARY.md) | 1 / 9 | Selection complete |
| R08 | [9 cards](L1/state_prediction/R08/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/R08/L1_LIBRARY.md) | 0 / 9 | Selection complete |
| R09 | [9 cards](L1/state_prediction/R09/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/R09/L1_LIBRARY.md) | 1 / 9 | Selection complete |
| R10 | [9 cards](L1/state_prediction/R10/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/R10/L1_LIBRARY.md) | 2 / 9 | Selection complete |
| R11 | [9 cards](L1/state_prediction/R11/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/R11/L1_LIBRARY.md) | 0 / 9 | Selection complete |
| R12 | [9 cards](L1/state_prediction/R12/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/R12/L1_LIBRARY.md) | 0 / 9 | Selection complete |
| TK01 | [9 cards](L1/state_prediction/TK01/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/TK01/L1_LIBRARY.md) | 2 / 9 | Selection complete |
| TK02 | [13 cards](L1/state_prediction/TK02/L1_LIBRARY.md) | [13 cards](L1-verified/state_prediction/TK02/L1_LIBRARY.md) | 0 / 13 | Selection complete |
| TK03 | [11 cards](L1/state_prediction/TK03/L1_LIBRARY.md) | [11 cards](L1-verified/state_prediction/TK03/L1_LIBRARY.md) | 0 / 11 | Selection complete |
| TK04 | [9 cards](L1/state_prediction/TK04/L1_LIBRARY.md) | [9 cards](L1-verified/state_prediction/TK04/L1_LIBRARY.md) | 0 / 9 | Selection complete |
| TK05 | [10 cards](L1/state_prediction/TK05/L1_LIBRARY.md) | [10 cards](L1-verified/state_prediction/TK05/L1_LIBRARY.md) | 0 / 10 | Selection complete |
| TK06 | [10 cards](L1/state_prediction/TK06/L1_LIBRARY.md) | [10 cards](L1-verified/state_prediction/TK06/L1_LIBRARY.md) | 0 / 10 | Selection complete |
| TK07 | [12 cards](L1/state_prediction/TK07/L1_LIBRARY.md) | [12 cards](L1-verified/state_prediction/TK07/L1_LIBRARY.md) | 0 / 12 | Selection complete |
| TK08 | [14 cards](L1/state_prediction/TK08/L1_LIBRARY.md) | [14 cards](L1-verified/state_prediction/TK08/L1_LIBRARY.md) | 0 / 14 | Selection complete |
| TK09 | [11 cards](L1/state_prediction/TK09/L1_LIBRARY.md) | [11 cards](L1-verified/state_prediction/TK09/L1_LIBRARY.md) | 0 / 11 | Selection complete |
| TK10 | [10 cards](L1/state_prediction/TK10/L1_LIBRARY.md) | [10 cards](L1-verified/state_prediction/TK10/L1_LIBRARY.md) | 0 / 10 | Selection complete |
| TK11 | [11 cards](L1/state_prediction/TK11/L1_LIBRARY.md) | [11 cards](L1-verified/state_prediction/TK11/L1_LIBRARY.md) | 1 / 11 | Selection complete |
| TK12 | [10 cards](L1/state_prediction/TK12/L1_LIBRARY.md) | [10 cards](L1-verified/state_prediction/TK12/L1_LIBRARY.md) | 0 / 10 | Selection complete |

### Multi-select

Draft prompt version `condition_counts_with_case_outcomes_v2`.

| Instance | Draft | Selected | Passed / checked | Status at collection |
| --- | --- | --- | ---: | --- |
| GB01 | [11 cards](L1/multi_select/GB01/L1_LIBRARY.md) | [11 cards](L1-verified/multi_select/GB01/L1_LIBRARY.md) | 9 / 11 | Selection complete |
| GB02 | [11 cards](L1/multi_select/GB02/L1_LIBRARY.md) | [11 cards](L1-verified/multi_select/GB02/L1_LIBRARY.md) | 5 / 11 | Selection complete |
| GB03 | [12 cards](L1/multi_select/GB03/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/GB03/L1_LIBRARY.md) | 7 / 12 | Selection complete |
| GB04 | [12 cards](L1/multi_select/GB04/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/GB04/L1_LIBRARY.md) | 8 / 12 | Selection complete |
| GB05 | [12 cards](L1/multi_select/GB05/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/GB05/L1_LIBRARY.md) | 7 / 12 | Selection complete |
| GB06 | [12 cards](L1/multi_select/GB06/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/GB06/L1_LIBRARY.md) | 8 / 12 | Selection complete |
| GB07 | [12 cards](L1/multi_select/GB07/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/GB07/L1_LIBRARY.md) | 8 / 12 | Selection complete |
| GB08 | [12 cards](L1/multi_select/GB08/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/GB08/L1_LIBRARY.md) | 8 / 12 | Selection complete |
| GB09 | [12 cards](L1/multi_select/GB09/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/GB09/L1_LIBRARY.md) | 7 / 12 | Selection complete |
| GB10 | [12 cards](L1/multi_select/GB10/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/GB10/L1_LIBRARY.md) | 8 / 12 | Selection complete |
| GB11 | [11 cards](L1/multi_select/GB11/L1_LIBRARY.md) | [11 cards](L1-verified/multi_select/GB11/L1_LIBRARY.md) | 8 / 11 | Selection complete |
| GB12 | [9 cards](L1/multi_select/GB12/L1_LIBRARY.md) | [9 cards](L1-verified/multi_select/GB12/L1_LIBRARY.md) | 7 / 9 | Selection complete |
| MR01 | [12 cards](L1/multi_select/MR01/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/MR01/L1_LIBRARY.md) | 6 / 12 | Selection complete |
| MR02 | [12 cards](L1/multi_select/MR02/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/MR02/L1_LIBRARY.md) | 7 / 12 | Selection complete |
| MR03 | [12 cards](L1/multi_select/MR03/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/MR03/L1_LIBRARY.md) | 4 / 12 | Selection complete |
| MR04 | [12 cards](L1/multi_select/MR04/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/MR04/L1_LIBRARY.md) | 4 / 12 | Selection complete |
| MR05 | [12 cards](L1/multi_select/MR05/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/MR05/L1_LIBRARY.md) | 7 / 12 | Selection complete |
| MR06 | [12 cards](L1/multi_select/MR06/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/MR06/L1_LIBRARY.md) | 8 / 12 | Selection complete |
| MR07 | [12 cards](L1/multi_select/MR07/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/MR07/L1_LIBRARY.md) | 6 / 12 | Selection complete |
| MR08 | [12 cards](L1/multi_select/MR08/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/MR08/L1_LIBRARY.md) | 5 / 12 | Selection complete |
| MR09 | [12 cards](L1/multi_select/MR09/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/MR09/L1_LIBRARY.md) | 4 / 12 | Selection complete |
| MR10 | [12 cards](L1/multi_select/MR10/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/MR10/L1_LIBRARY.md) | 5 / 12 | Selection complete |
| MR11 | [12 cards](L1/multi_select/MR11/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/MR11/L1_LIBRARY.md) | 6 / 12 | Selection complete |
| MR12 | [12 cards](L1/multi_select/MR12/L1_LIBRARY.md) | [12 cards](L1-verified/multi_select/MR12/L1_LIBRARY.md) | 4 / 12 | Selection complete |
| OL01 | [15 cards](L1/multi_select/OL01/L1_LIBRARY.md) | [15 cards](L1-verified/multi_select/OL01/L1_LIBRARY.md) | 2 / 15 | Selection complete |
| OL02 | [15 cards](L1/multi_select/OL02/L1_LIBRARY.md) | [15 cards](L1-verified/multi_select/OL02/L1_LIBRARY.md) | 5 / 15 | Selection complete |
| OL03 | [15 cards](L1/multi_select/OL03/L1_LIBRARY.md) | [15 cards](L1-verified/multi_select/OL03/L1_LIBRARY.md) | 4 / 15 | Selection complete |
| OL04 | [15 cards](L1/multi_select/OL04/L1_LIBRARY.md) | [15 cards](L1-verified/multi_select/OL04/L1_LIBRARY.md) | 2 / 15 | Selection complete |
| OL05 | [15 cards](L1/multi_select/OL05/L1_LIBRARY.md) | [15 cards](L1-verified/multi_select/OL05/L1_LIBRARY.md) | 1 / 15 | Selection complete |
| OL06 | [15 cards](L1/multi_select/OL06/L1_LIBRARY.md) | [15 cards](L1-verified/multi_select/OL06/L1_LIBRARY.md) | 2 / 15 | Selection complete |
| OL07 | [15 cards](L1/multi_select/OL07/L1_LIBRARY.md) | [15 cards](L1-verified/multi_select/OL07/L1_LIBRARY.md) | 2 / 15 | Selection complete |
| OL08 | [15 cards](L1/multi_select/OL08/L1_LIBRARY.md) | [15 cards](L1-verified/multi_select/OL08/L1_LIBRARY.md) | 2 / 15 | Selection complete |
| OL09 | [15 cards](L1/multi_select/OL09/L1_LIBRARY.md) | [15 cards](L1-verified/multi_select/OL09/L1_LIBRARY.md) | 5 / 15 | Selection complete |
| OL10 | [15 cards](L1/multi_select/OL10/L1_LIBRARY.md) | [15 cards](L1-verified/multi_select/OL10/L1_LIBRARY.md) | 4 / 15 | Selection complete |
| OL11 | [15 cards](L1/multi_select/OL11/L1_LIBRARY.md) | [15 cards](L1-verified/multi_select/OL11/L1_LIBRARY.md) | 4 / 15 | Selection complete |
| OL12 | [15 cards](L1/multi_select/OL12/L1_LIBRARY.md) | [15 cards](L1-verified/multi_select/OL12/L1_LIBRARY.md) | 2 / 15 | Selection complete |
| PR01 | [10 cards](L1/multi_select/PR01/L1_LIBRARY.md) | [10 cards](L1-verified/multi_select/PR01/L1_LIBRARY.md) | 7 / 10 | Selection complete |
| PR02 | [10 cards](L1/multi_select/PR02/L1_LIBRARY.md) | [10 cards](L1-verified/multi_select/PR02/L1_LIBRARY.md) | 5 / 10 | Selection complete |
| PR03 | [10 cards](L1/multi_select/PR03/L1_LIBRARY.md) | [10 cards](L1-verified/multi_select/PR03/L1_LIBRARY.md) | 7 / 10 | Selection complete |
| PR04 | [10 cards](L1/multi_select/PR04/L1_LIBRARY.md) | [10 cards](L1-verified/multi_select/PR04/L1_LIBRARY.md) | 6 / 10 | Selection complete |
| PR05 | [10 cards](L1/multi_select/PR05/L1_LIBRARY.md) | [10 cards](L1-verified/multi_select/PR05/L1_LIBRARY.md) | 9 / 10 | Selection complete |
| PR06 | [10 cards](L1/multi_select/PR06/L1_LIBRARY.md) | [10 cards](L1-verified/multi_select/PR06/L1_LIBRARY.md) | 6 / 10 | Selection complete |
| PR07 | [10 cards](L1/multi_select/PR07/L1_LIBRARY.md) | [10 cards](L1-verified/multi_select/PR07/L1_LIBRARY.md) | 6 / 10 | Selection complete |
| PR08 | [10 cards](L1/multi_select/PR08/L1_LIBRARY.md) | [10 cards](L1-verified/multi_select/PR08/L1_LIBRARY.md) | 7 / 10 | Selection complete |
| PR09 | [10 cards](L1/multi_select/PR09/L1_LIBRARY.md) | [10 cards](L1-verified/multi_select/PR09/L1_LIBRARY.md) | 4 / 10 | Selection complete |
| PR10 | [10 cards](L1/multi_select/PR10/L1_LIBRARY.md) | [10 cards](L1-verified/multi_select/PR10/L1_LIBRARY.md) | 6 / 10 | Selection complete |
| PR11 | [10 cards](L1/multi_select/PR11/L1_LIBRARY.md) | [10 cards](L1-verified/multi_select/PR11/L1_LIBRARY.md) | 4 / 10 | Selection complete |
| PR12 | [10 cards](L1/multi_select/PR12/L1_LIBRARY.md) | [10 cards](L1-verified/multi_select/PR12/L1_LIBRARY.md) | 6 / 10 | Selection complete |
