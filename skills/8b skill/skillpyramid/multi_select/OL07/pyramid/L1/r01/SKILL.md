---
name: appointment-required
description: |
  Ensures mandatory appointment section "a" is added to onboarding workflows through direct implementation
---

# Appointment Required

## Purpose
Adds the mandatory appointment section "a" to all onboarding workflows without external dependencies.

## When to Use
Always required for new hire onboarding processes.

## Inputs / Expected Context
- Onboarding request for new employee
- Employee attributes (cohort_training, support_requested, etc.)

## Workflow
1. Confirm appointment is scheduled and confirmed
2. Add section "a" (Appointment) to the onboarding draft

## Verification
Check that section "a" is present in the final onboarding draft.

## Constraints / Guardrails
- Must be included in all onboarding scenarios
- No exceptions based on employee attributes

## Output
Confirmed appointment section "a" added to onboarding workflow
