---
name: multi-select-ol02-r07
description: |
  Onboarding letter section inclusion logic using shared rules
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines required sections for onboarding letters using shared inclusion rules based on employee attributes.

## When to Use
Triggered when generating an onboarding letter and needing to determine which sections to include based on employee attributes.

## Inputs / Expected Context
- `cross_city_move`: Boolean indicating cross-city relocation
- `support_requested`: Boolean indicating relocation support request
- `normally_remote`: Boolean indicating remote work status
- `cohort_training`: Boolean indicating training participation
- `company_equipment`: Boolean indicating equipment provision
- `benefit_name`: String value for benefit sections

## Workflow
[reuse skill: section-inclusion-rules | when: determining section inclusion based on employee attributes | provides: applying section inclusion rules based on employee attributes]

## Verification
- Confirm section inclusion follows shared rules
- Validate no duplicate sections are created
- Ensure fields match reference data when included

## Constraints / Guardrails
- Must follow exactly the shared section inclusion logic
- Cannot override or modify the shared rules
- Always includes sections a and b as defined in the shared skill

## Output
- List of required sections with correct field values from the shared skill
- No duplicate sections
- All included sections meet policy conditions as defined in the shared skill
