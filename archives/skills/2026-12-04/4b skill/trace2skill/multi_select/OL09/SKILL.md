---
name: ol09-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Evaluate flags:
- cohort_training → include 'cohort_training_details' with training_date
- cross_city_move → include 'relocation_details' with access_slot, referral_code, and benefit_name
- company_equipment → include 'equipment_assignment' with equipment_type and access_slot (2027-06-14 11:00 UTC)
- support_requested → include 'relocation_support' with access_slot, referral_code, and benefit_name if cross_city_move is true
- normally_remote → include 'remote_work_details' with remote_equipment

Use reference sheet for all section values even if sections are not required.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Validate all section fields against reference material
2. Check each section's flag requirements (cohort_training, cross_city_move, etc.)
3. Include sections only if their flag is true; exclude otherwise
4. Map fields directly from reference data
5. Avoid duplicates and ensure no unnecessary sections
6. Submit only after all required sections are correctly added with valid fields
