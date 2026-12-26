---
name: ol12-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Section Requirements
- **a (Appointment)**: Always required for all new hires (OL12/R01, R04, R10, R13, R14, R17, R18, R20).
- **e (Relocation support)**: Required when cross_city_move=true (OL12/R04, R12, R19, R20), regardless of support_requested status.
- **d (Equipment handover)**: Required when company_equipment=true (OL12/R04, R11, R15), but may be added in some cases when company_equipment=false (e.g., R15). Excluded when company_equipment=false (OL12/R04).
- **x (Referral award)**: Always required based on policy (OL12/R01, R04, R08, R10, R13, R14, R17, R18, R20), despite no explicit fact linkage.
- **y (Anniversary benefit)**: Always required based on policy (OL12/R01, R04, R08, R10, R13, R14, R17, R20), despite no explicit fact linkage.
- **c (Training schedule)**: Required when cohort_training=true (OL12/R02, R11, R13), but may be added even when cohort_training=false (OL12/R13, R14, R17). No clear exclusion rule when cohort_training=false.
- **b (Onboarding contact)**: Sometimes added but not consistently required (e.g., excluded in OL12/R01, R04, R08, R17, R20). No definitive condition identified.
- **f (Remote access)**: Unresolved dependency on normally_remote (OL12/R12, R19). Not consistently required or excluded.

## Conflicts and Unresolved Cases
- **e** may be required by cross_city_move=true, but OL12/R01 (cross_city_move=false) excluded it despite support_requested=true.
- **d** is conditionally required by company_equipment=true, but added in R15 (company_equipment=false). Policy ambiguity remains.
- **c** is sometimes added when cohort_training=false (e.g., R13, R14, R17), conflicting with cluster-based rules.
- **x** and **y** are always added in successful cases (R01, R04, R08, R10, etc.), but no factual basis is evident.
- **b** and **f** have no clear policy linkage, leading to inconsistent inclusion/exclusion.
