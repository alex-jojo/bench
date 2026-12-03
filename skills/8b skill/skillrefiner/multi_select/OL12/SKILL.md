name: ol12-policy
description: Complete onboarding letter tasks using the instance policy.

# Onboarding letter

## Applicability rules

Use the instance's recorded evidence. Always include sections a (position/start_date) and b (contact details) unconditionally. Conditionally include:
- Section c if cohort_training is true
- Section d if company_equipment is true
- Section e if support_requested is true
- Section f if normally_remote is true
Exclude sections when their triggering attributes are false. Verify all attribute combinations defined in the policy before inclusion.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.