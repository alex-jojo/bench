---
name: multi-select-ol01-r07
description: |
  Onboarding workflow for cross-city remote employees with relocation support
---

# Onboarding for Cross-City Remote Employees

## Purpose
Handles onboarding for employees moving from another city who work remotely and require relocation support.

## When to Use
When cross_city_move = true, support_requested = true, and normally_remote = true.

## Inputs / Expected Context
- Employee start date
- Onboarding coordinator contact information
- Available time slots
- Relocation support requirements
- Remote work setup requirements

## Workflow
1. [reuse skill: appointment-scheduling | when: cross_city_move = true and support_requested = true and normally_remote = true | provides: Appointment (a)]
2. Schedule training based on cohort_training = true [reuse skill: training-scheduling | when: cohort_training = true | provides: Training schedule (c)]
3. Process referral award (x) and anniversary benefit (y) as optional components
4. Coordinate relocation support (e) based on untested policy conditions

## Verification
Confirm appointment scheduling in HR system, training schedule confirmation, and proper handling of referral/anniversary benefits.

## Constraints / Guardrails
- Must coordinate with onboarding contact for all sections
- Relocation support (e) status remains untested per policy
- Anniversary benefit (y) may be optional for remote employees

## Output
Onboarding plan including scheduled appointment, training, and benefits processing.
