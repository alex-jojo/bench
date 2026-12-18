---
name: onboarding-section-selection-with-appointment
description: |
  Selects onboarding sections based on employee attributes with mandatory appointment via appointment-required skill
---

# Onboarding Section Selection with Appointment

## Purpose
Selects onboarding sections based on employee attributes, including a mandatory appointment through the appointment-required skill.

## When to Use
When determining required sections for an onboarding workflow with employee attributes.

## Inputs / Expected Context
- `cohort_training` (boolean)
- `support_requested` (boolean)
- `normally_remote` (boolean)

## Workflow
[reuse skill: appointment-required | when: onboarding initiated | provides: mandatory appointment]

1. If `cohort_training` is true, add section **c** ("Training schedule").
2. If `support_requested` is false, exclude section **e** ("Relocation support").
3. If `normally_remote` is false, add section **f** ("Remote access").

## Verification
Check that section **a** ("Appointment") is present via the appointment-required skill and sections **c**/**f** are added based on conditions.

## Constraints / Guardrails
- Section **a** is always required through the reused skill.
- Logic for **c**/**f** follows policy but may require further validation.

## Output
Finalized onboarding sections including mandatory appointment and conditionally added components.
