---
name: multi-select-ol01-r03
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Mandatory Sections Reuse
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in onboarding letters based on employee attributes, reusing mandatory sections for consistency.

## When to Use
- When generating an onboarding letter for any employee
- As a rule-based system for conditional section inclusion

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `company_equipment`, `support_requested`, `cross_city_move`, `normally_remote`
- Reference data for all sections

## Workflow
1. [reuse skill: position-start-date-contact-details | when: always | provides: Position & Start Date and Contact Details]
2. If `cohort_training` is true, include Section C (Training Details)
3. If `company_equipment` is true, include Section D (Handover Details) and Section E (Equipment Details)
4. If `support_requested` is true, include Section F (Relocation Support)

## Verification
- Confirm mandatory sections "a" and "b" are included via reuse
- Validate conditional sections match their respective attribute triggers
- Ensure no duplicate sections are written

## Constraints / Guardrails
- Always include mandatory sections through reuse
- Conditional sections must follow exact attribute triggers
- Do not modify the reuse reference or its parameters

## Output
- A completed onboarding letter with mandatory sections and conditionally included sections based on employee attributes
