---
name: ol06-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Always include:
- Section a (Appointment) if cross_city_move = true
- Section b (Onboarding contact) as a universal requirement
- Section c (Training schedule) if cohort_training = true
- Section d (Equipment handover) if company_equipment = true
- Section e (Relocation support) if support_requested = true OR cross_city_move = true
- Section f (Remote access) if normally_remote = true
Never include sections x (Referral award) or y (Anniversary benefit) under any condition

## Procedure

1. Always add sections a (Appointment) and b (Onboarding contact)
2. Check facts in this order: cross_city_move → support_requested → cohort_training → normally_remote → company_equipment
3. Add sections based on fact values:
   - Add e if cross_city_move or support_requested = true
   - Add c if cohort_training = true
   - Add f if normally_remote = true
   - Add d if company_equipment = true
4. Skip x and y entirely
5. Verify all conditions explicitly against the Applicability rules above
