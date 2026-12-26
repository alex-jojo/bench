---
name: ol05-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Required Sections

- **a (Appointment)**: Always required (observed in all successful traces, including R01, R08, R10, R15, R19).
- **d (Equipment handover)**: Always required, even when company_equipment is false (R01, R15, R19 show inclusion despite false company_equipment).
- **e (Relocation support)**: Required when **support_requested = true** (R01, R11, R13, R16 confirm this; R08 is an exception but task success may involve other factors).
- **c (Training schedule)**: Required when **cohort_training = true** (R01, R20 confirm this; R15 shows inclusion when cohort_training = false but task success may involve other factors).
- **f (Remote access)**: Required when **normally_remote = true** (R10, R19 confirm this; R01 shows inclusion when normally_remote = false but task success may involve other factors).

### Excluded Sections

- **b (Onboarding contact)**: Not required unless cross_city_move = true (evidence is inconsistent; R02 shows exclusion when cross_city_move = false, but R10 shows inclusion when cross_city_move = true; no clear rule).
- **x (Referral award)** and **y (Anniversary benefit)**: Not required unless explicitly mentioned in the request (evidence is mixed; R08, R10, R11 include them without fact linkage, but R03, R04 show no reward for them, suggesting they are not universally required).

### Key Observations

- **R01**: Task success with d added despite company_equipment = false, and f added despite normally_remote = false.
- **R08**: Task success with e added despite support_requested = false, and x/y added without fact linkage.
- **R15**: Task success with c added despite cohort_training = false, and d added despite company_equipment = false.
- **R19**: Task success with d added despite company_equipment = false, and x added without fact linkage.
- **R02**: b excluded when cross_city_move = false, aligning with exclusion unless cross_city_move = true.

### Conflict Resolution

- **d (Equipment handover)** is always required despite company_equipment (R01, R15, R19).
- **e (Relocation support)** is conditionally required based on support_requested (R01, R11, R13, R16), but R08 shows an exception.
- **c (Training schedule)** is conditionally required based on cohort_training (R01, R20), but R15 shows inclusion when cohort_training = false.
- **x (Referral award)** and **y (Anniversary benefit)** are excluded unless explicitly mentioned (R03, R04 show no reward, but R08, R10, R11 include them without fact linkage).