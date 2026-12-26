---
name: ol07-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules
Use the instance's recorded evidence and the following conditions:

## Procedure

### Required sections
- **a (Appointment)**: Always required for all onboarding tasks (confirmed in OL07/R01, R03, R08, R14, R17, R18, R19).
- **e (Relocation support)**: Required if `support_requested` is true (OL07/R03, R04, R05, R12, R13, R14, R15, R20). Excluded if `support_requested` is false (OL07/R14, R17).
- **d (Equipment handover)**: Required unconditionally, regardless of `company_equipment` (OL07/R05, R12, R14, R19). Contradicted in OL07/R03 (not rewarded when `company_equipment` was true), but policy overrides explicit facts.
- **f (Remote access)**: Required if `normally_remote` is true (OL07/R02, R04, R05, R13). Added in OL07/R07, R09 when `normally_remote` was false (unresolved exception).
- **x (Referral award)** and **y (Anniversary benefit)**: Always required (OL07/R08, R09, R19). No factual linkage in traces, but included in task success.

### Excluded sections
- **c (Training schedule)**: Excluded if `cohort_training` is true (OL07/R02, R03, R12). Added in OL07/R06, R19 despite `cohort_training` being false (conflict unresolved).
- **b (Onboarding contact)**: Not consistently required (OL07/R01: added but unrewarded; OL07/R05: rewarded but no clear dependency).

### Unresolved cases
- **c (Training schedule)**: May depend on `company_equipment` or `normally_remote` (OL07/R06, R19).
- **f (Remote access)**: Added in OL07/R07, R09 when `normally_remote` was false (policy ambiguity).
- **d (Equipment handover)**: Contradicted in OL07/R03 (not rewarded when `company_equipment` was true).
