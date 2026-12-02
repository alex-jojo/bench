---
name: multi-select-ol12-r01
description: |
  Onboarding letter section inclusion rules with delegated mandatory sections
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which conditional sections to include in an onboarding letter based on employee attributes, delegating mandatory sections to a reusable skill.

## When to Use
When generating an onboarding letter for an employee with specific attributes affecting section requirements.

## Inputs / Expected Context
- Employee's position and start date (handled by reused skill)
- Employee's contact information (handled by reused skill)
- Attribute values: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote

## Workflow
1. [reuse skill: always-required-sections | when: letter generation | provides: foundational sections]
2. Include Section E (Relocation Support) if `support_requested` is true
3. Include Section D (Handover Details) if `cross_city_move` is false
4. Include Section C (Training) if `cohort_training` is true
5. Include Section F (Benefits) if `normally_remote` is true

## Verification
Confirm conditional sections are included based on attribute values while relying on the reused skill for mandatory sections.

## Constraints / Guardrails
- Must delegate mandatory sections to the always-required-sections skill
- Conditional sections follow the same attribute-based logic as before
- No changes to attribute-based inclusion rules for Sections C, D, E, F

## Output
An onboarding letter containing conditionally required sections based on employee attributes.
