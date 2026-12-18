---
name: appointment-required
description: |
  Ensures mandatory appointment section "a" is added to onboarding workflows through reusable component
---

# Appointment Required

## Purpose
Adds the mandatory appointment section "a" to all onboarding workflows using a standardized process.

## When to Use
Always required for new hire onboarding processes when section "a" needs to be included.

## Inputs / Expected Context
- Onboarding request for new employee
- Employee attributes (cohort_training, support_requested, etc.)

## Workflow
[reuse skill: appointment-required | when: mandatory appointment | provides: section "a"]
1. Confirm appointment is scheduled and confirmed
2. Add section "a" (Appointment) to the onboarding draft

## Verification
Check that section "a" is present in the final onboarding draft through this skill's execution.

## Constraints / Guardrails
- Must be included in all onboarding scenarios
- No exceptions based on employee attributes
- Cannot be bypassed or modified without explicit policy override

## Output
Confirmed appointment section "a" added to onboarding workflow via standardized process
