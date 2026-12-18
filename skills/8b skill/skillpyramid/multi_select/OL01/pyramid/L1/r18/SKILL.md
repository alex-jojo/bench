---
name: multi-select-ol01-r18
description: |
  Onboarding section selection with appointment scheduling
---

# Onboarding Section Selection

## Purpose
Determines required onboarding sections based on employee attributes and policy conditions.

## When to Use
When provisioning onboarding sections for new employees, considering relocation status, equipment provisions, and remote work policies.

## Inputs / Expected Context
- `support_requested` (boolean)
- `company_equipment` (boolean)
- `cross_city_move` (boolean)
- `normally_remote` (boolean)
- `cohort_training` (boolean)

## Workflow
1. [reuse skill: appointment-scheduling | when: always | provides: mandatory appointment]
2. If `support_requested` is true, include section e ("Relocation support")
3. If `company_equipment` is true, include section d ("Equipment handover")
4. Include section a ("Appointment") as a foundational requirement
5. Evaluate inclusion of sections f ("Remote access") and x ("Referral award") based on untested policies

## Verification
Confirm all required sections are included based on policy conditions and employee attributes.

## Constraints / Guardrails
- Appointment scheduling must occur before any other sections
- Relocation support and equipment handover are conditionally required
- Remote access and referral award inclusion remain untested

## Output
Curated list of onboarding sections including mandatory appointment scheduling
