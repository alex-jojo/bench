---
name: multi-select-ol09-r04
description: |
  Onboarding Section Selection Based on Employee Attributes
---

# Onboarding Section Selection Based on Employee Attributes

## Purpose
Selects required onboarding sections based on employee attributes and organizational policies.

## When to Use
When processing a new employee's onboarding work order with defined attributes.

## Inputs / Expected Context
- `cohort_training` (boolean): Indicates if cohort training is required.
- `company_equipment` (boolean): Indicates if company equipment will be issued.
- `cross_city_move` (boolean): Indicates if the employee is moving between cities.
- `support_requested` (boolean): Indicates if relocation support was requested.
- `normally_remote` (boolean): Indicates if the employee usually works remotely.

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
If `cohort_training` is true, add section `c` (Training schedule).  
If `company_equipment` is true, add section `d` (Equipment handover).  
If `cross_city_move` is true and `support_requested` is true, add section `e` (Relocation support).  
If `normally_remote` is true, add section `f` (Remote access).  

## Verification
Confirm sections `a`, `c`, `d`, `e`, and `f` are included based on attribute values.

## Constraints / Guardrails
- Section `a` (Appointment) is always required.  
- Sections `c` and `d` depend on explicit boolean attributes.  
- Sections `e` and `f` have conditional dependencies.  

## Output
Onboarding work order with required sections `a`, `c`, `d`, `e`, and/or `f` based on employee attributes.
