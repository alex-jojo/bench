---
name: multi-select-ol02-r09
description: |
  Onboarding Letter Section Inclusion (reuses atomic rules from section-inclusion-rules)
---

# Onboarding Letter Section Inclusion

[reuse skill: section-inclusion-rules | when: determining section inclusion | provides: atomic section inclusion logic]

## Purpose
Determines required onboarding letter sections by reusing atomic inclusion rules from `section-inclusion-rules`.

## When to Use
Triggered when determining which sections to include in an onboarding letter based on employee attributes.

## Inputs / Expected Context
- `cross_city_move`: Boolean indicating cross-city relocation
- `support_requested`: Boolean indicating relocation support request
- `normally_remote`: Boolean indicating remote work status
- `cohort_training`: Boolean indicating training participation
- `company_equipment`: Boolean indicating equipment provision
- `benefit_name`: String value for benefit sections

## Workflow
1. Delegate section inclusion logic to `section-inclusion-rules`
2. Always include sections `a` (Position/Start Date) and `b` (Contact Info)
3. Ensure no duplicates through policy enforcement

## Verification
- Confirm all required sections are present
- Validate no duplicate sections exist
- Check fields match reference data when included

## Constraints / Guardrails
- Sections must be written exactly once
- Inclusion depends on up to two attributes per section
- Always include sections `a` and `b` regardless of attributes
