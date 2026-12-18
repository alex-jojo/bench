---
name: multi-select-ol09-r15
description: |
  Skill that requires conditional sections based on employee attributes, with mandatory appointment handled by reused skill
---

# Multi-Select Onboarding Section Selector

## Purpose
Determines required onboarding sections based on employee attributes, delegating mandatory appointment to a specialized skill.

## When to Use
When evaluating required onboarding sections for an employee with known attributes.

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
If cohort_training is true, add section "c" (Training schedule).  
If company_equipment is true, add section "d" (Equipment handover).  
If support_requested is true, add section "e" (Relocation support).  
If normally_remote is true, add section "f" (Remote access).  

## Verification
Confirm "a" (Appointment) is included via reuse reference, and conditional sections are added based on attribute values.

## Constraints / Guardrails
- "a" (Appointment) is always required through reuse
- Conditional sections depend on explicit attribute values
- Cannot add "x" (Referral award) or "y" (Anniversary benefit) without additional policy linkage

## Output
Onboarding work order with mandatory appointment and conditionally required sections based on employee attributes
