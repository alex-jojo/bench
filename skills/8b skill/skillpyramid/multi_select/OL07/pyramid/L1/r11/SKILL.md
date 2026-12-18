---
name: onboarding-section-selection-with-appointment
description: |
  Selects onboarding sections based on employee attributes, delegating appointment requirements to a specialized skill
---

# Onboarding Section Selection with Appointment

## Purpose
Selects required onboarding sections based on employee attributes while delegating appointment management to a specialized skill.

## When to Use
When selecting onboarding sections for new hires requiring an appointment.

## Inputs / Expected Context
- Employee attributes: cohort_training, support_requested, normally_remote
- Onboarding workflow requirements

## Workflow
[reuse skill: appointment-required | when: mandatory appointment | provides: section "a"]
1. Evaluate cohort_training = true → add section "c" (Training schedule)
2. Check support_requested = true → add section "e" (Relocation support)
3. Verify normally_remote = true → add section "f" (Remote access)

## Verification
Confirm section "a" is present via reuse and other sections are added based on attribute evaluations.

## Constraints / Guardrails
- Must include appointment section through reuse
- Other sections depend on specific employee attributes
- No direct section additions for "a"

## Output
Onboarding draft with mandatory appointment section "a" and conditional sections "c", "e", "f" based on employee attributes
