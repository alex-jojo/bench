---
name: ol07-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Use the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine required sections:

- Include "Cohort Training" (section c) if cohort_training is true
- Include "Handover" (section d) and "Relocation" (section e) if cross_city_move is true; include "Relocation Support" (section e) if support_requested is true
- Include "Equipment Issuance" (section y) if company_equipment is true
- Include "Remote Work Details" (section g) if normally_remote is true
- Always include sections d and f when cross_city_move is true. Validate "access_slot" date in section f against reference data and confirm "relocation_contact" in section e matches reference values.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Evaluate employee attributes to identify required sections
2. Verify section uniqueness before writing
3. Write sections with exact field values from reference sheet (e.g., section e.relocation_contact)
4. Validate "access_slot" date in section f and "relocation_contact" in section e against reference data
5. Submit only after all required sections are correctly appended with accurate fields.
