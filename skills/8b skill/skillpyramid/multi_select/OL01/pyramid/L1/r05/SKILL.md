---
name: multi-select-ol01-r05
description: |
  Onboarding section selection with mandatory appointment scheduling
---

# Onboarding Section Selection

## Purpose
Selects required onboarding sections based on employee attributes, with mandatory appointment scheduling as a foundational step.

## When to Use
When configuring onboarding workflows for new employees, ensuring all required sections are included based on their specific circumstances.

## Inputs / Expected Context
- Employee attributes: support_requested, cross_city_move, company_equipment, normally_remote
- Onboarding coordinator contact information
- Available time slots for appointments

## Workflow
1. [reuse skill: appointment-scheduling | when: onboarding required | provides: confirmed appointment]
2. If support_requested = true, add section e (Relocation support)
3. If cross_city_move = true and company_equipment = true, add section d (Equipment handover)
4. If normally_remote = true, add section f (Remote access)
5. Always include section a (Appointment) as a mandatory first step

## Verification
Confirm appointment record exists in HR system and required sections are included based on employee attributes.

## Constraints / Guardrails
- Appointment scheduling is mandatory and must occur before any other sections
- Relocation support (e) only required when explicitly requested
- Equipment handover (d) only required for cross-city moves
- Remote access (f) only required for remote workers

## Output
Complete set of required onboarding sections with confirmed appointment details
