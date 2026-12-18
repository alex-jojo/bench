---
name: ol10-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

### Required sections
- **a (Appointment)**: Always required. Added in all traces (OL10/R02, OL10/R09, OL10/R12).
- **c (Training schedule)**: Required if `normally_remote` is true (OL10/R05, OL10/R08, OL10/R12).
- **d (Equipment handover)**: Required if `company_equipment` is false (OL10/R04, OL10/R06, OL10/R19).
- **e (Relocation support)**: Required if both `cross_city_move` and `support_requested` are true (OL10/R08, OL10/R13, OL10/R14).
- **y (Anniversary benefit)**: Always required (OL10/R09, OL10/R14, OL10/R18).

### Excluded sections
- **b (Onboarding contact)**: No consistent policy linkage (OL10/R18 shows reward but no clear rule).
- **f (Remote access)**: Required only if `normally_remote` is true and `company_equipment` is true (OL10/R10, OL10/R17, OL10/R19).
- **x (Referral award)**: No policy evidence (OL10/R02, OL10/R06, OL10/R18).

## Procedure
Read the current task, apply the policy, and use the available tools to finish.
