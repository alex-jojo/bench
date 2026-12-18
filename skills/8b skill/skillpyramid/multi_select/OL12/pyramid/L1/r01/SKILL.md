---
name: multi-select-ol12-r01
description: |
  Ensures mandatory appointment and conditional benefits for employees staying in the same city who request relocation support and work remotely
---

# Multi-Select OL12 R01

## Purpose
Adds mandatory appointment and conditional benefits for employees staying in the same city who request relocation support and work remotely.

## When to Use
- When cross_city_move = false
- When support_requested = true
- When normally_remote = true

## Inputs / Expected Context
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]
- Adds section 'a' (Appointment) to the draft via reuse
- Adds section 'x' (Referral award) as a fixed policy benefit
- Adds section 'y' (Anniversary benefit) for new hire recognition

## Verification
- Confirm section 'a' is present via reuse
- Validate sections 'x' and 'y' are added
- Ensure no policy exceptions override mandatory requirements

## Constraints / Guardrails
- Cannot remove mandatory appointment section
- Referral award is always added regardless of context
- Anniversary benefit applies to all new hires

## Output
- Section 'a' (Appointment) added via reuse
- Sections 'x' (Referral award) and 'y' (Anniversary benefit) added
