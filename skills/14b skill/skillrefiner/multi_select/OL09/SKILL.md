---
name: ol09-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Required sections
- **a (Appointment)**: Always required (observed in all successful traces, including R02, R05, R06, R07, R09, R10, R13, R18, R20)
- **e (Relocation support)**: Required when support_requested is true (R08, R15, R16, R19), excluded when support_requested is false (R01, R06, R09)
- **d (Equipment handover)**: Required when company_equipment is true (R04, R08, R14, R19), excluded when company_equipment is false (R06, R09). Contradicted in R05 where company_equipment=false but d was added and rewarded.
- **c (Training schedule)**: Required when cohort_training is true (R16, R19), inconsistently applied when cohort_training is false (R10).
- **f (Remote access)**: Required when normally_remote is true (R01, R16), but excluded when normally_remote is false (R14, R17). Contradicted in R14 where normally_remote=false but f was added.

### Untested/Unresolved sections
- **x (Referral award)**: Added in multiple traces (R02, R05, R06, R07, R10, R13, R18) without explicit factual linkage. No clear dependency on support_requested, cross_city_move, or other facts.
- **y (Anniversary benefit)**: Added in R02, R05, R06, R07, R09, R10, R13, R18 without any mention of anniversaries in the request. No factual basis identified.

### Excluded sections
- **b (Onboarding contact)**: Not consistently required or excluded across traces.
- **x (Referral award)** and **y (Anniversary benefit)**: Not required unless explicitly tied to untested conditions (e.g., support_requested=true for x in R05, R18). Contradicted by traces where they were added without factual basis (R03, R12).
