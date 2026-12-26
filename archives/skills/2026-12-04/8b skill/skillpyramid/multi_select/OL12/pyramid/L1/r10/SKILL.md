---
name: multi-select-ol12-r10
description: |
  Onboarding letter section inclusion rules with mandatory sections delegated to a shared skill
---

# Multi-Select Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, delegating mandatory sections to a shared skill.

## When to Use
When generating an onboarding letter for an employee with specific attributes affecting section requirements.

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `normally_remote`, `cross_city_move`, `support_requested`, `company_equipment`
- Reference data for section fields

## Workflow
1. [reuse skill: always-required-sections | when: base structure required | provides: Position/Start Date, Contact Information]
2. If `cohort_training` is true, include Section C (Training Session/Date)
3. If `normally_remote` is true, include Section F (Access Slot)
4. If `cross_city_move` is true and `support_requested` is true, include Section D (Handover Method/Date)
5. If `company_equipment` is true, include Section G (Benefit Name)
6. If `support_requested` is true, include Section E (Relocation Support)

## Verification
Confirm all required sections are included with correct field values matching the reference data. Mandatory sections must always be present.

## Constraints / Guardrails
- Must include exactly the fields specified for each section
- Conditional sections depend on up to two attributes as per policy
- No duplicate sections allowed

## Output
A complete onboarding letter with mandatory and attribute-based sections correctly included
