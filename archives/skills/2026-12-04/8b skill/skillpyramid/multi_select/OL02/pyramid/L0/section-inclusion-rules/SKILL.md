---
name: section-inclusion-rules
description: |
  Determines required onboarding letter sections based on employee attributes and avoids duplicates
---

# Section Inclusion Rules

## Purpose
Defines conditions for including onboarding letter sections based on employee attributes, ensuring required sections are included exactly once.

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
1. Always include sections `a` (Position/Start Date) and `b` (Contact Info)
2. Include section `d` (Handover Details) if `cross_city_move` is true
3. Include section `e` (Relocation Support) if both `cross_city_move` and `support_requested` are true
4. Include section `f` (Access Slot) if `normally_remote` is true
5. Include section `c` (Training Details) if `cohort_training` is true
6. Include section `y` (Benefit) if `benefit_name` exists in reference data
7. Ensure each section is written only once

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

[reuse skill: section-inclusion-rules | when: attribute evaluation | provides: section inclusion logic]
