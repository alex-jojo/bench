---
name: multi-select-ol02-r16
description: |
  Determines onboarding letter sections using shared inclusion rules
---

# Section Inclusion Rules

## Purpose
[reuse skill: section-inclusion-rules | when: determining section inclusion | provides: atomic section inclusion logic]

## When to Use
Triggered when evaluating which onboarding letter sections to include based on employee attributes.

## Inputs / Expected Context
- `cross_city_move`: Boolean indicating cross-city relocation
- `support_requested`: Boolean indicating relocation support request
- `normally_remote`: Boolean indicating remote work status
- `cohort_training`: Boolean indicating training participation
- `company_equipment`: Boolean indicating equipment provision

## Workflow
1. [reuse skill: section-inclusion-rules | when: attribute-based section inclusion | provides: precise inclusion conditions]
2. Validate sections against reference data
3. Submit final letter with exactly one copy of each required section

## Verification
- Confirm all required sections are present
- Validate no duplicate sections exist
- Check fields match reference data when included

## Constraints / Guardrails
- Sections must be written exactly once
- Inclusion depends on up to two attributes per section
- Always include sections `a` and `b` regardless of attributes

## Output
- List of required sections with correct field values
- No duplicate sections
- All included sections meet policy conditions
