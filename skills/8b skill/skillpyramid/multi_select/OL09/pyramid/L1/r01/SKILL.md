---
name: multi-select-ol09-r01
description: |
  Onboarding workflow with mandatory appointment and conditional sections
---

# Onboarding Workflow

## Purpose
Manages the core onboarding process including mandatory appointment and conditional section additions based on organizational policies.

## When to Use
When initiating an onboarding workflow for an employee with defined attributes like equipment provision, relocation status, and remote work patterns.

## Inputs / Expected Context
- `cohort_training` (boolean)
- `company_equipment` (boolean)
- `cross_city_move` (boolean)
- `support_requested` (boolean)
- `normally_remote` (boolean)

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
Add section "a" (Appointment) as the first required step.  
If `company_equipment` is false, add section "d" (Equipment handover).  
If `support_requested` is true and `cross_city_move` is true, add section "e" (Relocation support).  
If `normally_remote` is true, add section "f" (Remote access).  
Monitor for additional requirements based on policy triggers.

## Verification
Confirm section "a" is included. Verify conditional sections match policy rules.

## Constraints / Guardrails
- "a" (Appointment) is always required.
- "e" (Relocation support) only adds when both `support_requested` and `cross_city_move` are true.
- No section may be added without policy validation.

## Output
Onboarding work order with mandatory appointment and conditionally required sections.
