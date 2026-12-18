---
name: ol08-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

### Section e (Relocation support)
- **Required** when `support_requested = true` (OL08/R02, R10, R13, R16, R19). Excluded when `support_requested = false` (OL08/R07, R20).

### Section d (Equipment handover)
- **Required** when `company_equipment = true` (OL08/R13, R17, R18). Excluded when `company_equipment = false` (OL08/R03, R07).

### Section a (Appointment)
- **Required** when `cross_city_move = true` (OL08/R09, R12). Untested when `cross_city_move = false` but `support_requested = true` (OL08/R10). 

### Section b (Onboarding contact)
- **Required** when `cross_city_move = true` (OL08/R09, R12). Untested in cases where `cross_city_move = true` but not added (OL08/R11).

### Section c (Training schedule)
- **Required** when `cohort_training = true` (OL08/R15, R17). Excluded when `cohort_training = false` (OL08/R03, R07). 

### Section x (Referral award) and y (Anniversary benefit)
- **Untested** in all cases. No explicit policy conditions (OL08/R01, R03, R05, R08, R18, R19).

## Procedure
Read the current task, apply the policy, and use the available tools to finish.
