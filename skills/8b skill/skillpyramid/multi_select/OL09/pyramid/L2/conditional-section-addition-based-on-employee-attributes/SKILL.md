---
name: conditional-section-addition-based-on-employee-attributes
description: |
  Abstract skill for conditionally adding onboarding sections based on employee attributes and policy rules
---

# Conditional Section Addition Based on Employee Attributes

## Purpose
Determines required onboarding sections by evaluating employee attributes against policy conditions, ensuring mandatory sections are always included and conditional sections are added based on boolean triggers.

## When to Use
When processing an onboarding work order with defined employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).

## Inputs / Expected Context
- `cohort_training` (boolean): Indicates if cohort training is required
- `company_equipment` (boolean): Indicates if company equipment will be issued
- `cross_city_move` (boolean): Indicates if the employee is moving between cities
- `support_requested` (boolean): Indicates if relocation support was requested
- `normally_remote` (boolean): Indicates if the employee usually works remotely

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
Add section "a" (Appointment) as the foundational step.  
If `cohort_training` is true, add section "c" (Training schedule).  
If `company_equipment` is true, add section "d" (Equipment handover).  
If `cross_city_move` is true and `support_requested` is true, add section "e" (Relocation support).  
If `normally_remote` is true, add section "f" (Remote access).  

## Verification
Confirm section "a" is included via reuse reference. Verify conditional sections match policy rules based on attribute values.

## Constraints / Guardrails
- "a" (Appointment) is always required through reuse reference
- "e" (Relocation support) requires both `support_requested` and `cross_city_move` to be true
- No section may be added without explicit policy validation
- Sections "b" (Onboarding contact), "x" (Referral award), and "y" (Anniversary benefit) are excluded as they lack consistent policy linkage

## Output
Onboarding work order with mandatory section "a" and conditionally required sections "c", "d", "e", or "f" based on employee attributes
