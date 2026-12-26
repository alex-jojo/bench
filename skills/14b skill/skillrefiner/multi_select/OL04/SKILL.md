---
name: ol04-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence and the following policy-derived conditions:

## Procedure

### Section Requirements

1. **Appointment (a)**: Universally required for all cases. Always add 'a'.
2. **Equipment handover (d)**: Required regardless of 'company_equipment' status. Always add 'd'.
3. **Referral award (x)**: Universally required. Always add 'x'.
4. **Anniversary benefit (y)**: Universally required. Always add 'y'.
5. **Relocation support (e)**: Required if 'cross_city_move' is true, regardless of 'support_requested'.
6. **Training schedule (c)**: Required if 'cohort_training' is true.
7. **Remote access (f)**: Required if 'normally_remote' is true.

### Exclusions

- **Onboarding contact (b)**: Excluded unless explicitly tied to unobserved contextual factors.
- **Relocation support (e)**: Excluded if 'cross_city_move' is false.

### Untested Cases

- **Training schedule (c)**: May be required in some cases where 'cohort_training' is false, but no clear policy or evidence supports this. Not added unless explicitly triggered.
- **Remote access (f)**: May be required in some cases where 'normally_remote' is false, but no clear policy or evidence supports this. Not added unless explicitly triggered.

### Conflict Resolution

- When 'cross_city_move' is true, 'e' is required even if 'support_requested' is false (OL04/R11).
- 'd' is required regardless of 'company_equipment' (OL04/R14, R06, R01).
- 'x' and 'y' are universally required despite no explicit factual linkage (OL04/R07, R16).
- 'c' is conditionally required based on 'cohort_training' (OL04/R03, R19).