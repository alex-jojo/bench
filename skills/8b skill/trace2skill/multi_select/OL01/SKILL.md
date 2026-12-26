---
name: ol01-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Mandatory sections
- **a** (Appointment) and **b** (Onboarding contact) are always required
- **d** (Equipment handover) is always required regardless of `company_equipment`

### Conditional sections
- **e** (Relocation support) required if `support_requested` is true **and** `cross_city_move` is true
- **c** (Training schedule) required if `cohort_training` is true, or if `normally_remote` is true **and** `cohort_training` is false
- **f** (Remote access) required if `normally_remote` is true **or** `company_equipment` is true
- **x** (Referral award) required if `cross_city_move` is true **or** (`normally_remote` is true **and** `company_equipment` is false)
- **y** (Anniversary benefit) is optional

Verify all additions against the five facts before submission.

## Procedure

1. Check `cross_city_move` first: add **b** (Onboarding contact) if true
2. Evaluate `normally_remote` and `cohort_training`: add **c** if `cohort_training` is true, or **f** if `normally_remote` is true and `cohort_training` is false
3. Check `support_requested` and `cross_city_move`: add **e** if both are true
4. Validate `company_equipment`: add **d** (always required) and **f** if `company_equipment` is true
5. Add **a** (Appointment) and **b** (Onboarding contact) as mandatory
6. Include **y** (Anniversary benefit) only if explicitly required by other factors
7. Submit only after confirming all conditions are met and no extras exist
