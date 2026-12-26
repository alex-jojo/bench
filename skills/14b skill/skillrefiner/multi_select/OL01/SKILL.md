---
name: ol01-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Section Rules

- **a (Appointment)**: Always required. Confirmed by all traces where it was rewarded (e.g., OL01/R05, R06, R09, R19) despite varying facts.
- **b (Onboarding contact)**: Excluded. No consistent requirement across traces (e.g., OL01/R02 task success without it, R03 reward with it).
- **c (Training schedule)**: Required if **cohort_training** is true (e.g., R04, R07, R19). Excluded when false (e.g., R14 task success without it).
- **d (Equipment handover)**: Required if **company_equipment** is true (e.g., R18, R19). Excluded when false (e.g., R02, R04 task success without it).
- **e (Relocation support)**: Required if **support_requested** is true (e.g., R09, R10, R18). Excluded when false (e.g., R02, R14 task success without it). Exception: R01 added it despite **support_requested** = false, but this may be an untested edge case.
- **f (Remote access)**: Required if **normally_remote** is true (e.g., R01, R20). Excluded when false (e.g., R02, R14 task success without it).
- **x (Referral award)**: Always required. Added in all successful traces (e.g., R02, R03, R04) regardless of **cross_city_move** or other facts.
- **y (Anniversary benefit)**: Always required. Added in all successful traces (e.g., R02, R03, R04) regardless of **cross_city_move** or other facts.

## Conflict Resolution

- **e (Relocation support)**: Confirmed by R09/R10/R18 (support_requested = true → required). R01 (support_requested = false but added) is an untested exception.
- **d (Equipment handover)**: Confirmed by R18/R19 (company_equipment = true → required). R04 (company_equipment = false but added) is an untested exception.
- **x/y**: Policy-mandated for all new hires (R02/R03/R04/R18/R20). No factual dependency.

## Key Observations

- Traces with **task_success = true** consistently include **a, x, y** (e.g., R02, R04, R18).
- **c** and **d** depend on **cohort_training** and **company_equipment** respectively, with exceptions in R14 (c excluded) and R04 (d added despite company_equipment = false).
- **f** aligns with **normally_remote** (R01, R20) but R04 shows an exception (normally_remote = true, f excluded).
- **e** is tied to **support_requested** (R09/R10/R18) but R01 shows an untested inclusion when support_requested = false.
