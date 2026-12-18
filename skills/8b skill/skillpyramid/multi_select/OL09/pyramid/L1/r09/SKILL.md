---
name: multi-select-ol09-r09
description: |
  Manages onboarding sections with conditional additions based on employee attributes
---

# Onboarding Section Manager

## Purpose
Determines required onboarding sections based on employee attributes and policy conditions.

## When to Use
When evaluating which sections to include in an onboarding work order.

## Inputs / Expected Context
- `cross_city_move` (boolean): Indicates if the employee is relocating
- `support_requested` (boolean): Indicates if relocation support was requested
- `cohort_training` (boolean): Indicates if cohort training is required
- `normally_remote` (boolean): Indicates if the employee usually works remotely
- `start_date` (date): Employee's start date

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
If `cross_city_move` is true and `support_requested` is false, add section "x" (Referral award) for relocation.  
If `cohort_training` is true, the appointment is handled by the dedicated appointment-onboarding skill.  
If `start_date` aligns with an anniversary (unresolved condition), consider adding section "y" (Anniversary benefit) as an optional addition.

## Verification
Confirm section "a" is included via the reuse reference, "x" is added for relocation, and "y" is considered based on the unresolved anniversary condition.

## Constraints / Guardrails
- Section "e" (Relocation support) is explicitly excluded when `support_requested` is false
- Section "c" (Training schedule) remains untested for inclusion when `cohort_training` is true
- Section "y" inclusion remains unresolved due to lack of explicit policy linkage

## Output
Sections "a" (Appointment) via reuse, "x" (Referral award) for relocation, and potential "y" (Anniversary benefit) based on unresolved conditions
