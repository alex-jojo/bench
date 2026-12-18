---
name: multi-select-ol01-r02
description: |
  Onboarding section selection when cross_city_move is true and support_requested is false
---

# Onboarding Section Selection (Cross-City, No Support Requested)

## Purpose
Determines required onboarding sections for employees moving across cities without requesting relocation support.

## When to Use
When `cross_city_move` is true and `support_requested` is false. This applies to employees relocating to a new city but not seeking additional relocation assistance.

## Inputs / Expected Context
- `cross_city_move`: Boolean indicating if the employee is moving between cities
- `support_requested`: Boolean indicating if relocation support was requested
- `cohort_training`: Boolean indicating if cohort training is required
- `normally_remote`: Boolean indicating if the employee typically works remotely
- `company_equipment`: Boolean indicating if company-provided equipment is needed

## Workflow
1. [reuse skill: appointment-scheduling | when: cross_city_move is true | provides: mandatory appointment scheduling]
2. If `cohort_training` is false but `cross_city_move` or `normally_remote` is true, add **c (Training schedule)**
3. Add **x (Referral award)** as part of cross-city onboarding package
4. Skip **e (Relocation support)** since `support_requested` is false

## Verification
- Confirm appointment scheduling record exists (from appointment-scheduling)
- Verify training schedule is present when required
- Ensure referral award section is included

## Constraints / Guardrails
- Appointment scheduling must complete before other sections
- Training schedule is required if relocation or remote work status is true
- Referral award is mandatory for cross-city moves
- Relocation support section is explicitly excluded

## Output
Set of required sections: a (Appointment), c (Training schedule), and x (Referral award)
