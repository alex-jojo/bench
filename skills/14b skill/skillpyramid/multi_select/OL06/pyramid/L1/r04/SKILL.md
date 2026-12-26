---
name: multi-select-ol06-r04
description: |
  Provisional Skill with Universal Appointment Reuse
---

# Provisional Skill with Universal Appointment Reuse

## Purpose
Select onboarding sections based on employee facts while ensuring mandatory inclusion of the Appointment section through policy reuse.

## When to Use
When processing onboarding tasks that require conditional section selection based on employee attributes like remote work status or equipment needs.

## Inputs / Expected Context
- Employee facts: normally_remote, company_equipment, cohort_training, support_requested, cross_city_move
- Policy rule: universal-appointment-requirement (always triggers section "a")

## Workflow
1. [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory inclusion of section "a" (Appointment)]
2. Evaluate employee facts to determine conditional requirements:
   - Add section "f" (Remote access) if `normally_remote` is true
   - Consider policy-driven additions for "e", "x", and "y" despite lack of direct fact triggers
   - Exclude "c" and "d" when `cohort_training` and `company_equipment` are true but sections are not required

## Verification
- Confirm section "a" is included via the universal-appointment-requirement policy
- Validate conditional inclusions match employee facts and policy defaults

## Constraints / Guardrails
- Must not exclude section "a" under any circumstances
- Conditional inclusions must align with documented policy rules
- Exclusions require explicit policy justification

## Output
Onboarding draft containing mandatory section "a" and conditionally selected sections based on employee attributes and policy defaults
