---
name: multi-select-ol01-r06
description: |
  Onboarding Section Selection Rules with atomic appointment reuse
---

# Onboarding Section Selection Rules

## Purpose
Determines required onboarding sections based on employee attributes and policy conditions.

## When to Use
When configuring onboarding workflows for new employees. Always includes standard sections unless explicitly excluded by policy.

## Inputs / Expected Context
- `cohort_training` (boolean)
- `normally_remote` (boolean)
- `support_requested` (boolean)
- `cross_city_move` (boolean)
- `company_equipment` (boolean)

## Workflow
1. [reuse skill: appointment-scheduling | when: onboarding initiated | provides: mandatory appointment]
2. If `cohort_training` is true, include Training Schedule (c)
3. If `normally_remote` is true, include Remote Access (f)
4. Always include Onboarding Contact (b) as standard
5. Exclude Relocation Support (e) when `support_requested` is false
6. Exclude Equipment Handover (d) when `company_equipment` is false

## Verification
Confirm all required sections are included based on policy conditions. Verify appointment scheduling was completed through the referenced skill.

## Constraints / Guardrails
- Cannot exclude standard sections (a, b) under any conditions
- Must follow exact policy conditions for conditional sections
- Relocation support (e) is excluded by default unless requested

## Output
Curated list of required onboarding sections with mandatory appointment scheduling confirmed
