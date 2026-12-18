---
name: multi-select-ol03-r04
description: |
  Adds required sections for cross-city moves with relocation support requests
---

# Cross-City Relocation Onboarding

## Purpose
Adds mandatory sections for employees relocating from another city who have requested relocation support

## When to Use
When cross_city_move = true and support_requested = true

## Inputs / Expected Context
- cross_city_move (boolean)
- support_requested (boolean)

## Workflow
[reuse skill: appointment-requirement | when: cross_city_move = true and support_requested = true | provides: mandatory appointment section]
Add section 'x' (Referral award)
Add section 'y' (Anniversary benefit)

## Verification
Confirm presence of sections 'a', 'x', and 'y' in the onboarding draft

## Constraints / Guardrails
- Must include all three sections when conditions are met
- Cannot omit 'a' under any circumstance

## Output
Onboarding draft containing Appointment (a), Referral award (x), and Anniversary benefit (y) sections
