---
name: multi-select-ol12-r20
description: |
  Onboarding letter section inclusion with conditional rules using shared foundational sections
---

# Onboarding Letter Section Inclusion with Conditional Rules

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, delegating foundational sections to a shared skill.

## When to Use
When generating an onboarding letter for an employee with attributes that determine section inclusion.

## Inputs / Expected Context
- Employee's position and start date (handled by shared skill)
- Employee's contact name and email address (handled by shared skill)
- Boolean attributes: cross_city_move, support_requested, cohort_training, normally_remote
- Company equipment provision status

## Workflow
[reuse skill: always-required-sections | when: foundational employee details are needed | provides: Position & Start Date (a), Contact Info (b)]

1. If `cross_city_move` is true, include Section d (Handover Method & Date)
2. If `support_requested` is true, include Section c (Relocation Support)
3. If `cohort_training` is true, include Section e (Training)
4. If `normally_remote` is true and `company_equipment` is false, include Section f (Remote Work Setup)

## Verification
Confirm:
- Sections a/b are present via shared skill
- Conditional sections d/c/e/f appear based on attribute values
- No duplicate sections
- All fields match reference data

## Constraints / Guardrails
- Cannot modify shared skill sections a/b
- Must preserve attribute-based conditional logic
- Sections c/e/f are optional and attribute-dependent
- Must handle conflicts between attributes (e.g., remote work + equipment provision)

## Output
A complete onboarding letter with mandatory foundational sections and conditionally included sections based on employee attributes.
