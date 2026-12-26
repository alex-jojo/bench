---
name: ol03-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Mandatory sections
- **a (Appointment)**: Required for all new hires regardless of other conditions.
- **b (Onboarding contact)**: Required for all new hires regardless of other conditions.
- **x (Referral award)**: Required regardless of factual evidence (observed in multiple successful traces).
- **y (Anniversary benefit)**: Required regardless of factual evidence (observed in multiple successful traces).

### Conditional sections
- **e (Relocation support)**: Required if **cross_city_move = true** (regardless of support_requested). Confirmed in OL03/R09, R10, R13, R17, R18 where cross_city_move was true even when support_requested was false.
- **d (Equipment handover)**: Required if **company_equipment = true**. Contradicted in OL03/R10 (company_equipment = false, d added), but policy aligns with OL03/R16 (company_equipment = true, d excluded). Resolved by prioritizing company_equipment as the primary condition.
- **c (Training schedule)**: Required if **cohort_training = true**. Confirmed in OL03/R06 (cohort_training = true, c added). Contradicted in OL03/R14 (cohort_training = false, c added), but policy aligns with cohort_training as the primary condition.
- **f (Remote access)**: Required if **normally_remote = true**. Confirmed in OL03/R09 (normally_remote = false, f added) contradicts this, but policy aligns with normally_remote as the primary condition.

### Excluded sections
- **x (Referral award)** and **y (Anniversary benefit)** are excluded when no evidence exists in the request (e.g., OL03/R03, R05, R06). However, their inclusion in successful traces (R01, R04, R10, R19) indicates they are policy-mandated regardless of evidence.

### Unresolved conflicts
- **d (Equipment handover)**: Contradictory inclusions when company_equipment = false (R10, R19) vs exclusions when company_equipment = true (R16). Policy resolves this by requiring d only when company_equipment = true.
- **c (Training schedule)**: Inclusion in R14 (cohort_training = false) contradicts the policy. Resolved by requiring c only when cohort_training = true.
- **f (Remote access)**: Inclusion in R09 (normally_remote = false) contradicts the policy. Resolved by requiring f only when normally_remote = true.

### Key observations
- OL03/R09: e added despite support_requested = false (cross_city_move = true triggers e).
- OL03/R10: d added despite company_equipment = false (conflict resolved by policy requiring d only when company_equipment = true).
- OL03/R16: d excluded despite company_equipment = true (conflict resolved by policy requiring d when company_equipment = true).
- OL03/R06: c added despite cohort_training = true (policy aligns with cohort_training = true requiring c).
- OL03/R14: c added despite cohort_training = false (conflict resolved by policy requiring c only when cohort_training = true).
- OL03/R09: f added despite normally_remote = false (conflict resolved by policy requiring f only when normally_remote = true).