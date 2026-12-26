name: ol09-policy
description: Complete onboarding letter tasks using the instance policy.

# Onboarding letter

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy Rules
1. Always include sections a (position/start date) and b (contact info) regardless of attributes
2. Include section c (training) only if cohort_training is true
3. Include section d (equipment) only if company_equipment is true
4. Include section e (relocation details) only if cross_city_move is true (overrides support_requested status)
5. Include section f (access slot) only if normally_remote is true AND cross_city_move is false
6. Exclude all other sections not directly tied to tested attributes
7. Verify field values match reference data exactly before adding sections
8. Check section_required_by_policy() guardrail before writing to prevent duplicates/unnecessary sections