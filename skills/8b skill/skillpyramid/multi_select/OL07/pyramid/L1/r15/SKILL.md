---
name: onboarding-mandatory-appointment
description: |
  Adds the mandatory appointment section "a" to onboarding workflows using the appointment-required skill
---

# Onboarding Mandatory Appointment

## Purpose
Ensures the mandatory appointment section "a" is added to all onboarding workflows through the appointment-required skill.

## When to Use
When selecting onboarding sections for new hires requiring a mandatory appointment.

## Inputs / Expected Context
- Onboarding request for new employee
- Employee attributes (cohort_training, support_requested, etc.)

## Workflow
[reuse skill: appointment-required | when: mandatory appointment | provides: section "a"]
1. Confirm appointment is scheduled and confirmed
2. Add section "a" (Appointment) to the onboarding draft

## Verification
Check that section "a" is present in the final onboarding draft.

## Constraints / Guardrails
- Must be included in all onboarding scenarios
- No exceptions based on employee attributes

## Output
Confirmed appointment section "a" added to onboarding workflow
