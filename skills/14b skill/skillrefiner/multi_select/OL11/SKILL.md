---
name: ol11-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence to determine required sections.

## Procedure

### Required Sections
- **a (Appointment)**: Always required (rewarded in all successful traces, e.g., OL11/R05, R07, R11, R14, R16, R17, R20).
- **e (Relocation support)**: Required if **support_requested = true** (confirmed in OL11/R08, R13, R18, R20; excluded when false in R03, R04, R13, R17).
- **d (Equipment handover)**: Required if **company_equipment = true** (e.g., R18, R20), but may be excluded when false (R03, R04, R17). Contradictions exist (R05 includes d when company_equipment = false), but policy aligns with company_equipment.
- **c (Training schedule)**: Required if **cohort_training = true** (R16, R18), but may be excluded when false (R07, R11, R13). Contradictions exist (R16 includes c when cohort_training = false), but policy aligns with cohort_training.

### Excluded Sections
- **x (Referral award)**: Unrelated to facts (no evidence in R03, R04, R05, R07, R08, R10, R19). Excluded unless explicitly requested.
- **y (Anniversary benefit)**: Unrelated to facts (no evidence in R03, R04, R05, R07, R08, R10, R19). Excluded unless explicitly requested.
- **f (Remote access)**: Required if **normally_remote = true** (R16, R20), but may be excluded when false (R03, R04, R07, R08, R13, R18). Contradictions exist (R05 includes f when normally_remote = false), but policy aligns with normally_remote.

### Unresolved Cases
- **d (Equipment handover)**: Contradictory evidence (R05 includes d when company_equipment = false; R07 excludes d when company_equipment = true).
- **c (Training schedule)**: Contradictory evidence (R16 includes c when cohort_training = false; R07 excludes c when cohort_training = true).
- **f (Remote access)**: Contradictory evidence (R05 includes f when normally_remote = false; R16 includes f when normally_remote = false).
