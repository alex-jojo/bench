# Component installation v5 single-action evaluation

Qwen3-4B completed the paired evaluation on 2026-11-23. Direct accepted 38 of 144 work orders (26.39%). Given rules accepted 132 of 144 (91.67%).

[Per-episode grades](results.json) and [fixture verification](fixture-verification.json) accompany this report.

Instances: CU01, CU02, CU03, CU04, CU05, CU06, CU07, CU08, CU09, CU10, CU11, CU12.

One real Qwen3-4B run per work order and condition. All raw requests, responses, installation receipts and grades were replayed against the original inputs.

| Condition | Accepted | Accepted in minimum calls | Mean process score | Model calls |
|---|---:|---:|---:|---:|
| direct | 38/144 | 37/144 | 0.264 | 186 |
| given_rules | 132/144 | 130/144 | 0.951 | 683 |

| Work order | Direct | Given rules |
|---|---|---|
| CU01-Q01 | missing_prerequisite | accepted |
| CU01-Q02 | missing_prerequisite | accepted |
| CU01-Q03 | missing_prerequisite | accepted |
| CU01-Q04 | accepted | accepted |
| CU01-Q05 | missing_prerequisite | accepted |
| CU01-Q06 | missing_prerequisite | accepted |
| CU01-Q07 | missing_prerequisite | accepted |
| CU01-Q08 | missing_prerequisite | accepted |
| CU01-Q09 | missing_prerequisite | accepted |
| CU01-Q10 | missing_prerequisite | accepted |
| CU01-Q11 | accepted | accepted |
| CU01-Q12 | accepted | accepted |
| CU02-Q01 | missing_prerequisite | accepted |
| CU02-Q02 | missing_prerequisite | accepted |
| CU02-Q03 | missing_prerequisite | accepted |
| CU02-Q04 | accepted | accepted |
| CU02-Q05 | missing_prerequisite | accepted |
| CU02-Q06 | missing_prerequisite | accepted |
| CU02-Q07 | missing_prerequisite | accepted |
| CU02-Q08 | missing_prerequisite | accepted |
| CU02-Q09 | missing_prerequisite | accepted |
| CU02-Q10 | missing_prerequisite | accepted |
| CU02-Q11 | accepted | accepted |
| CU02-Q12 | accepted | accepted |
| CU03-Q01 | missing_prerequisite | accepted |
| CU03-Q02 | missing_prerequisite | accepted |
| CU03-Q03 | missing_prerequisite | accepted |
| CU03-Q04 | accepted | accepted |
| CU03-Q05 | missing_prerequisite | accepted |
| CU03-Q06 | missing_prerequisite | accepted |
| CU03-Q07 | missing_prerequisite | accepted |
| CU03-Q08 | missing_prerequisite | repeated_installation |
| CU03-Q09 | missing_prerequisite | accepted |
| CU03-Q10 | missing_prerequisite | accepted |
| CU03-Q11 | accepted | accepted |
| CU03-Q12 | accepted | accepted |
| CU04-Q01 | missing_prerequisite | accepted |
| CU04-Q02 | missing_prerequisite | accepted |
| CU04-Q03 | missing_prerequisite | accepted |
| CU04-Q04 | accepted | accepted |
| CU04-Q05 | missing_prerequisite | accepted |
| CU04-Q06 | missing_prerequisite | accepted |
| CU04-Q07 | missing_prerequisite | missing_prerequisite |
| CU04-Q08 | accepted | accepted |
| CU04-Q09 | missing_prerequisite | accepted |
| CU04-Q10 | missing_prerequisite | accepted |
| CU04-Q11 | accepted | accepted |
| CU04-Q12 | accepted | accepted |
| CU05-Q01 | missing_prerequisite | accepted |
| CU05-Q02 | missing_prerequisite | accepted |
| CU05-Q03 | missing_prerequisite | accepted |
| CU05-Q04 | accepted | accepted |
| CU05-Q05 | missing_prerequisite | accepted |
| CU05-Q06 | missing_prerequisite | accepted |
| CU05-Q07 | missing_prerequisite | accepted |
| CU05-Q08 | missing_prerequisite | accepted |
| CU05-Q09 | missing_prerequisite | accepted |
| CU05-Q10 | missing_prerequisite | accepted |
| CU05-Q11 | accepted | accepted |
| CU05-Q12 | accepted | accepted |
| CU06-Q01 | missing_prerequisite | accepted |
| CU06-Q02 | missing_prerequisite | accepted |
| CU06-Q03 | missing_prerequisite | accepted |
| CU06-Q04 | accepted | accepted |
| CU06-Q05 | missing_prerequisite | accepted |
| CU06-Q06 | missing_prerequisite | missing_requested_output |
| CU06-Q07 | missing_prerequisite | accepted |
| CU06-Q08 | missing_prerequisite | accepted |
| CU06-Q09 | missing_prerequisite | accepted |
| CU06-Q10 | missing_prerequisite | accepted |
| CU06-Q11 | accepted | accepted |
| CU06-Q12 | accepted | accepted |
| CU07-Q01 | missing_prerequisite | accepted |
| CU07-Q02 | missing_prerequisite | accepted |
| CU07-Q03 | missing_prerequisite | accepted |
| CU07-Q04 | accepted | accepted |
| CU07-Q05 | missing_prerequisite | accepted |
| CU07-Q06 | missing_prerequisite | accepted |
| CU07-Q07 | missing_prerequisite | accepted |
| CU07-Q08 | missing_prerequisite | accepted |
| CU07-Q09 | missing_prerequisite | accepted |
| CU07-Q10 | missing_prerequisite | accepted |
| CU07-Q11 | accepted | accepted |
| CU07-Q12 | accepted | accepted |
| CU08-Q01 | missing_prerequisite | accepted |
| CU08-Q02 | missing_prerequisite | accepted |
| CU08-Q03 | missing_prerequisite | missing_prerequisite |
| CU08-Q04 | accepted | accepted |
| CU08-Q05 | missing_prerequisite | accepted |
| CU08-Q06 | missing_prerequisite | accepted |
| CU08-Q07 | missing_prerequisite | missing_prerequisite |
| CU08-Q08 | missing_prerequisite | accepted |
| CU08-Q09 | missing_prerequisite | accepted |
| CU08-Q10 | missing_prerequisite | accepted |
| CU08-Q11 | accepted | accepted |
| CU08-Q12 | accepted | accepted |
| CU09-Q01 | missing_prerequisite | missing_requested_output |
| CU09-Q02 | missing_prerequisite | accepted |
| CU09-Q03 | missing_prerequisite | accepted |
| CU09-Q04 | accepted | accepted |
| CU09-Q05 | missing_prerequisite | missing_requested_output |
| CU09-Q06 | missing_prerequisite | accepted |
| CU09-Q07 | missing_prerequisite | missing_prerequisite |
| CU09-Q08 | accepted | accepted |
| CU09-Q09 | missing_prerequisite | accepted |
| CU09-Q10 | missing_prerequisite | accepted |
| CU09-Q11 | accepted | accepted |
| CU09-Q12 | accepted | accepted |
| CU10-Q01 | missing_prerequisite | accepted |
| CU10-Q02 | missing_prerequisite | accepted |
| CU10-Q03 | missing_prerequisite | accepted |
| CU10-Q04 | accepted | accepted |
| CU10-Q05 | missing_prerequisite | accepted |
| CU10-Q06 | missing_prerequisite | missing_requested_output |
| CU10-Q07 | missing_prerequisite | missing_prerequisite |
| CU10-Q08 | missing_prerequisite | accepted |
| CU10-Q09 | missing_prerequisite | accepted |
| CU10-Q10 | missing_prerequisite | accepted |
| CU10-Q11 | accepted | accepted |
| CU10-Q12 | accepted | accepted |
| CU11-Q01 | missing_prerequisite | accepted |
| CU11-Q02 | missing_prerequisite | accepted |
| CU11-Q03 | missing_prerequisite | accepted |
| CU11-Q04 | accepted | accepted |
| CU11-Q05 | missing_prerequisite | accepted |
| CU11-Q06 | missing_prerequisite | accepted |
| CU11-Q07 | missing_prerequisite | accepted |
| CU11-Q08 | missing_prerequisite | accepted |
| CU11-Q09 | missing_prerequisite | missing_requested_output |
| CU11-Q10 | missing_prerequisite | accepted |
| CU11-Q11 | accepted | accepted |
| CU11-Q12 | accepted | accepted |
| CU12-Q01 | missing_prerequisite | accepted |
| CU12-Q02 | missing_prerequisite | accepted |
| CU12-Q03 | missing_prerequisite | accepted |
| CU12-Q04 | accepted | accepted |
| CU12-Q05 | missing_prerequisite | accepted |
| CU12-Q06 | missing_prerequisite | accepted |
| CU12-Q07 | missing_prerequisite | missing_prerequisite |
| CU12-Q08 | missing_prerequisite | accepted |
| CU12-Q09 | missing_prerequisite | accepted |
| CU12-Q10 | missing_prerequisite | accepted |
| CU12-Q11 | accepted | accepted |
| CU12-Q12 | accepted | accepted |
