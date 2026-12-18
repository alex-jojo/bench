---
name: always-appointment
description: |
  Ensures the mandatory inclusion of the Appointment section during onboarding workflows
---

# Always Appointment

## Purpose
Guarantees the mandatory inclusion of the Appointment (a) section in all onboarding processes by reusing a standardized appointment requirement.

## When to Use
- When initiating any onboarding workflow
- When policy mandates an appointment as a foundational requirement

## Inputs / Expected Context
- No explicit input required beyond the onboarding workflow initiation
- No conditional dependencies on employee attributes (always applies)

## Workflow
[reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]
- Automatically adds section 'a' (Appointment) to the onboarding draft
- No conditional evaluation required for section 'a' inclusion

## Verification
- Confirm section 'a' is present in the draft
- Validate no policy exceptions override the mandatory requirement

## Constraints / Guardrails
- Cannot be excluded under any documented policy
- No dependencies on employee attributes (always applies)
- Must be reused before evaluating conditional sections

## Output
- Section 'a' (Appointment) added to the onboarding draft
