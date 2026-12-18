---
name: multi-select-ol09-r12
description: |
  Onboarding workflow with mandatory appointment and conditional sections
---

# Multi-Select Onboarding R12

## Purpose
Manages onboarding sections based on employee attributes and policy conditions.

## When to Use
When processing onboarding work orders with defined employee characteristics.

## Inputs / Expected Context
- company_equipment (boolean)
- support_requested (boolean)
- cross_city_move (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
Add section "d" (Equipment handover) when `company_equipment` is true  
Exclude "e" (Relocation support) when both `support_requested` and `cross_city_move` are false  
Exclude "x" (Referral award) and "y" (Anniversary benefit) as they lack policy justification  
Possibly include "f" (Remote access) when `normally_remote` is true (untested condition)

## Verification
Confirm "a" (Appointment) is included via reuse, "d" is added when applicable, and excluded sections are properly omitted.

## Constraints / Guardrails
- Always requires "a" through reuse
- "d" depends on company_equipment
- "e" excluded under specified conditions
- "f" inclusion remains untested

## Output
Onboarding sections configured based on employee attributes and policy requirements
