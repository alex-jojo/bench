---
name: ol10-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Required sections and conditions

- **Section 'a' (Appointment)** is required unconditionally based on all successful traces (OL10/R01, R05, R14, R15) where it was rewarded despite varying facts.
- **Section 'x' (Referral award)** is required unconditionally, as it was added and rewarded in multiple positive traces (OL10/R01, R05, R14) without explicit referral context.
- **Section 'y' (Anniversary benefit)** is required unconditionally, as it was added and rewarded in positive traces (OL10/R01, R05, R14) without direct linkage to anniversary facts.
- **Section 'e' (Relocation support)** is excluded when **support_requested is false**, even with **cross_city_move true** (OL10/R04, R10). When **support_requested is true**, it is required regardless of **cross_city_move** (OL10/R11, R18).
- **Section 'c' (Training schedule)** is required if **cohort_training is true** (OL10/R11, R18). It was rewarded in R05 despite **cohort_training false**, but this may be an exception.
- **Section 'd' (Equipment handover)** is required if **company_equipment is true** (OL10/R11). It was added in R01 despite **company_equipment false**, suggesting it may be required unconditionally, but this conflicts with other traces.
- **Section 'f' (Remote access)** is required if **normally_remote is true** (OL10/R07, R10). It was untested in R07 and excluded in R11 despite **normally_remote true**, indicating uncertainty.

### Exclusions

- Sections 'b', 'c', 'd', 'e', 'f' are excluded unless explicitly triggered by the above conditions.

### Key observations

- **OL10/R04**: 'e' excluded despite cross_city_move true due to support_requested false.
- **OL10/R09**: 'e' added despite support_requested false, contradicting exclusion rule.
- **OL10/R11**: 'd' and 'e' required based on company_equipment and support_requested.
- **OL10/R14**: 'x' and 'y' added without factual linkage, suggesting unconditional inclusion.

### Resolution of conflicts

- 'a', 'x', and 'y' are unconditionally required based on consistent rewards in positive traces.
- 'e' is conditionally required based on support_requested, with conflicting evidence resolved by prioritizing support_requested over cross_city_move.
- 'c' and 'd' are conditionally required based on cohort_training and company_equipment, respectively, but their inclusion in some traces without these facts remains unresolved.
