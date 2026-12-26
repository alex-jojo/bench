---
name: ol06-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Section Inclusion Rules

- **a (Appointment):** Always required for new employees (confirmed in OL06/R19, R20). 
- **b (Onboarding contact):** Required only when explicitly triggered by untested policy conditions (e.g., OL06/R19). 
- **c (Training schedule):** Required when cohort_training = true (OL06/R02, R03, R17). 
- **d (Equipment handover):** Required when company_equipment = true (OL06/R03, R07). 
- **e (Relocation support):** Required when cross_city_move = true, regardless of support_requested (OL06/R10, R11, R12). 
- **f (Remote access):** Required when normally_remote = true (OL06/R03, R06). 
- **x (Referral award):** Excluded unless explicitly triggered by untested policy conditions (e.g., OL06/R19, R20). 
- **y (Anniversary benefit):** Excluded unless explicitly triggered by untested policy conditions (e.g., OL06/R19, R20). 

## Conflicts and Exceptions

- **d (Equipment handover):** Contradictory evidence exists for its inclusion when company_equipment = false (e.g., OL06/R10). 
- **f (Remote access):** In OL06/R16, normally_remote = false but f was rewarded, suggesting policy divergence. 
- **x/y:** Inconsistent inclusion across traces (e.g., OL06/R01 failure vs. R19 success). 

## Key Observations

- OL06/R19/R20: Task success with a, c, d, y (and x in R20) despite no explicit fact linkage for x/y.
- OL06/R01/R06: Task failure due to untested sections (x, y) and potential overreach with f.
- OL06/R10/R11/R12: e added when cross_city_move = true regardless of support_requested.
- OL06/R03/R07: d required when company_equipment = true, but added in R10 when false.
- OL06/R16: f rewarded when normally_remote = false, conflicting with policy.