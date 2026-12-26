---
name: multi-select-ol02-r03
description: |
  Determines onboarding letter sections using reusable inclusion rules
---

# Section Inclusion Delegate

## Purpose
Delegates section inclusion logic to the canonical `section-inclusion-rules` skill, ensuring proper section selection based on employee attributes.

## When to Use
Triggered when determining onboarding letter sections for employees with attribute-based inclusion criteria.

## Inputs / Expected Context
- `cross_city_move`: Boolean indicating cross-city relocation
- `support_requested`: Boolean indicating relocation support request
- `normally_remote`: Boolean indicating remote work status
- `cohort_training`: Boolean indicating training participation
- `company_equipment`: Boolean indicating equipment provision

## Workflow
[reuse skill: section-inclusion-rules | when: attribute-based section selection | provides: atomic inclusion logic]
1. Execute the canonical section inclusion rules from `section-inclusion-rules`
2. Ensure sections are written exactly once per policy
3. Validate fields match reference data for included sections

## Verification
- Confirm all required sections are present
- Validate no duplicate sections exist
- Check fields match reference data when included

## Constraints / Guardrails
- Must use exactly one copy of each required section
- Inclusion depends on up to two attributes per section
- Always include sections `a` and `b` regardless of attributes

## Output
- List of required sections with correct field values
- No duplicate sections
- All included sections meet policy conditions
