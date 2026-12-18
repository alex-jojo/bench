---
name: multi-select-ol09-r11
description: |
  Skill for onboarding section selection with appointment requirement
---

# Onboarding Section Selection

## Purpose
Determines required sections for onboarding based on employee attributes, delegating appointment management to a dedicated skill.

## When to Use
When selecting sections for an onboarding work order involving an employee with known attributes.

## Inputs / Expected Context
- cohort_training (bool)
- company_equipment (bool)
- cross_city_move (bool)
- support_requested (bool)
- normally_remote (bool)

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
Add section "a" (Appointment) as the first required step in every onboarding workflow.  
If cohort_training = true, add section "c" (Training schedule).  
If company_equipment = true, add section "d" (Equipment handover).  
If normally_remote = true, add section "f" (Remote access).  

## Verification
Confirm sections "a", "c", "d", and "f" are included based on attribute values.

## Constraints / Guardrails
- Section "a" is always required
- Sections "c", "d", and "f" depend on specific attribute values
- Section "e" (Relocation support) is not required when support_requested = false

## Output
Sections "a", "c", "d", and "f" added to the onboarding work order based on employee attributes
