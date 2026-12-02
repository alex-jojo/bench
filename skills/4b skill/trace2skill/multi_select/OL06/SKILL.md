---
name: ol06-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Use the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine section inclusion:
- cohort_training → section a (training info)
- cross_city_move → sections d (relocation details) and e (relocation contact)
- support_requested → section e (relocation contact)
- company_equipment → section c (equipment details)
- normally_remote → section f (remote setup)
Use reference sheet for field value mapping. Check for duplicates: no section ID may appear more than once in the draft.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Validate all five attributes to determine required sections
2. Map reference data to each section's fields based on the employee's attributes
3. Add sections to draft in any order, ensuring first-time field accuracy
4. Verify no duplicates or extra sections
5. Use write_section tool for each required section with exact field values from work order
6. Submit only when all required sections have correct fields on their first addition. Avoid extra sections or duplicates.
