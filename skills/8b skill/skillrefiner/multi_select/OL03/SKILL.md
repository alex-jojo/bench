---
name: ol03-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Required sections

- **a (Appointment)**: Always required. Reward is 1 in all traces (R01-R20) where it is added.
- **b (Onboarding contact)**: Required if `cross_city_move` is true. Confirmed in R02, R07, R10, R13, R17.
- **d (Equipment handover)**: Required if `company_equipment` is true. Confirmed in R06, R08, R19 (even when `company_equipment` is false, indicating a policy override).
- **e (Relocation support)**: Required if `support_requested` is true. Confirmed in R03, R05, R15, R19, and R02 (despite `cross_city_move` being false).
- **c (Training schedule)**: Only required if `cohort_training` is true. Confirmed in R05, R07, R13, R17, but omitted in R01 (no explicit policy linkage).

## Excluded sections

- **f (Remote access)**: No clear policy linkage. Added in R03 (normally_remote true) but not rewarded, and omitted in R05 (normally_remote true).
- **x (Referral award)**: No policy justification. Added in R01, R04, R09, R13, but not rewarded.
- **y (Anniversary benefit)**: No policy justification. Added in R01, R04, R09, R13, but not rewarded.

## Key observations

- **R01**: `cohort_training` true but `c` omitted; `company_equipment` true but `d` omitted (contradiction resolved by R19).
- **R03**: `support_requested` true but `e` omitted (contradiction resolved by R05, R15).
- **R19**: `company_equipment` false but `d` added (policy override confirmed).

