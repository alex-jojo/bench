---
name: ol04-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

### Always added
- a (Appointment) is always added based on onboarding timeline.
- b (Onboarding contact) is always added as a standard requirement for new hires.

### Conditional additions
- c (Training schedule) is added when cohort_training is true.
- d (Equipment handover) is added when company_equipment is true.
- e (Relocation support) is added when cross_city_move is true.
- f (Remote access) is added when normally_remote is true.

### Excluded
- x (Referral award) and y (Anniversary benefit) are not required as they are not linked to any fact in the request.
