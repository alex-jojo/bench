name: ol11-policy
description: Complete onboarding letter tasks using the instance policy.

# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Policy

1. Always include sections a (position/start date) and b (contact info) regardless of other attributes.
2. Include section e (relocation contact/deadline) if cross_city_move is true.
3. Include section f (access slot) if normally_remote is true or start_date is provided.
4. Exclude sections c (equipment) and d (training) when company_equipment or cohort_training are false.
5. Validate all section field values against reference data before writing.
6. Prevent duplicate sections by checking draft contents.
7. Never include referral_code section under any conditions.

### Implementation

Use write_section with exact field values from reference data. Submit only when all required sections are correctly included with valid fields.