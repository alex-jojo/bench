---
name: multi-select-ol12-r17
description: |
  Ensures mandatory Appointment (a) section for relocation scenarios while handling Referral award (x) and Anniversary benefit (y) as conditional requirements
---

# Multi-Select OL12 R17

## Purpose
Handles onboarding section requirements for employees relocating with support requests, ensuring mandatory appointment while conditionally adding referral award and anniversary benefit.

## When to Use
- When cross_city_move = true and support_requested = true
- During relocation onboarding workflows

## Inputs / Expected Context
- cross_city_move (boolean)
- support_requested (boolean)
- employee start date (for anniversary calculation)

## Workflow
[reuse skill: always-appointment | when: cross_city_move = true and support_requested = true | provides: Appointment (a)]
- Evaluates conditional requirements for sections x (Referral award) and y (Anniversary benefit)
- No conditional evaluation required for section 'a' inclusion

## Verification
- Confirm section 'a' is present in the draft (via reuse)
- Validate conditional addition of sections x and y based on policy
- Ensure no policy exceptions override mandatory requirements

## Constraints / Guardrails
- Cannot be excluded under relocation scenarios
- Relies on always-appointment for mandatory section enforcement
- Anniversary benefit eligibility depends on start date

## Output
- Section 'a' (Appointment) added to the onboarding draft
- Conditional addition of sections x (Referral award) and y (Anniversary benefit) based on policy
