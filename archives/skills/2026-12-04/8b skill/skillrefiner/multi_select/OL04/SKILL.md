name: ol04-policy
description: Complete onboarding letter tasks using the instance policy.

# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Policy

1. Always include sections 'a' (position/start_date) and 'b' (contact_info) regardless of attributes.
2. Include section 'c' (training_session/date) only when cohort_training is true.
3. Include section 'e' (relocation_contact/deadline) when support_requested is true or cross_city_move is true.
4. Exclude section 'd' (company_equipment) when company_equipment is false.
5. Include section 'f' (access_slot) only when normally_remote is true and verify date format matches reference material.
6. Never include section 'x' (referral_code) under any conditions.

### Implementation

- Check draft for existing sections before writing
- Validate section 'f' date against reference material
- Use exact field names and values from reference sheet
- Ensure exactly one copy of each required section