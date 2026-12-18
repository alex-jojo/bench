---
name: onboarding-section-selection-with-mandatory-appointment
description: |
  Selects required onboarding sections including a mandatory appointment via appointment-required skill
---

# Onboarding Section Selection with Mandatory Appointment

## Purpose
Selects required onboarding sections, including a mandatory appointment for all new hires.

## When to Use
For onboarding workflows requiring section "a" (Appointment) as a base requirement, with additional sections based on employee attributes.

## Inputs / Expected Context
- New hire onboarding request
- Employee attributes: cohort_training, support_requested, cross_city_move, normally_remote, company_equipment

## Workflow
[reuse skill: appointment-required | when: new hire onboarding | provides: mandatory appointment]
1. If normally_remote is true, add section "f" (Remote access)
2. If cross_city_move is true and support_requested is true, add section "e" (Relocation support)
3. If cohort_training is true, add section "c" (Training schedule)
4. If company_equipment is false, add section "d" (Equipment handover)

## Verification
Confirm section "a" is included via the reused appointment-required skill and other sections are added based on attribute values.

## Constraints / Guardrails
- Must always include section "a" through the shared skill
- Other sections depend on specific attribute values
- No automatic inclusion of sections "x" or "y" without explicit evidence

## Output
Onboarding draft with mandatory appointment section "a" and conditionally added sections based on employee attributes
