---
name: ol09-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Key Facts
- Add **b (Onboarding contact)** always
- Add **a (Appointment)** always
- Add **c (Training schedule)** if cohort_training is true
- Add **d (Equipment handover)** if company_equipment is true
- Add **e (Relocation support)** if support_requested is true
- Add **f (Remote access)** if normally_remote is true
- Add **y (Anniversary benefit)** only if explicitly stated in the request

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all five facts: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
2. Apply sections based on fact truth values (e.g., support_requested → e, company_equipment → d)
3. Ensure 'b' and 'a' are always included
4. Exclude 'x' (Referral award) unless explicitly required by policy
5. Submit only when all required sections are added and no unneeded sections are present
