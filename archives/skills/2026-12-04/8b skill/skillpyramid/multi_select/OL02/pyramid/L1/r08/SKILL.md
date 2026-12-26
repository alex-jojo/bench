---
name: multi-select-ol02-r08
description: |
  Onboarding Letter Section Inclusion - Delegates to standardized rules
---

# Onboarding Letter Section Inclusion

## Purpose
Determines required onboarding letter sections by reusing standardized inclusion rules from section-inclusion-rules.

## When to Use
Triggered when determining section inclusion for onboarding letters based on employee attributes.

## Inputs / Expected Context
- `cross_city_move`: Boolean indicating cross-city relocation
- `support_requested`: Boolean indicating relocation support request
- `normally_remote`: Boolean indicating remote work status
- `cohort_training`: Boolean indicating training participation
- `company_equipment`: Boolean indicating equipment provision
- `benefit_name`: String value for benefit sections

## Workflow
[reuse skill: section-inclusion-rules | when: determining section inclusion | provides: standardized section rules]

## Verification
- Confirm section inclusion follows rules from section-inclusion-rules
- Validate no duplicate sections exist
- Ensure fields match reference data when included

## Constraints / Guardrails
- Must delegate section inclusion logic to section-inclusion-rules
- Cannot reimplement section rules independently
- Maintains policy compliance with attribute-based inclusion

## Output
- List of required sections with correct field values from section-inclusion-rules
- No duplicate sections
- All included sections meet policy conditions
