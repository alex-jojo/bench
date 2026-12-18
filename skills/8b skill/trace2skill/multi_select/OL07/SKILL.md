---
name: ol07-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Mandatory Sections
- **a** (Appointment) and **b** (Onboarding contact) are always required.
- **d** (Equipment handover) is required if `company_equipment` is true.

### Fact-Dependent Sections
- **c** (Training schedule): Required if `cohort_training` is true.
- **e** (Relocation support): Required if `support_requested` or `cross_city_move` is true.
- **f** (Remote access): Required if `normally_remote` is true.

### Exclusions
- **x** (Referral award) and **y** (Anniversary benefit) are only added if explicitly triggered in the work order.

## Procedure

1. Add **a** (Appointment) and **b** (Onboarding contact) unconditionally.
2. Check:
   - Add **d** if `company_equipment` is true.
   - Add **c** if `cohort_training` is true.
   - Add **e** if `support_requested` or `cross_city_move` is true.
   - Add **f** if `normally_remote` is true.
3. Exclude **x**/**y** unless explicitly stated.
4. Use `add_section` for each required ID, ensuring no duplicates.
5. Submit final draft.
