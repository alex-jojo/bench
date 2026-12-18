---
name: multi-select-ol09-r06
description: |
  Skill for selecting onboarding sections based on cross_city_move and normally_remote flags
---

# Multi-Select Onboarding Sections R06

## Purpose
Determines required onboarding sections when cross_city_move and normally_remote conditions are both true.

## When to Use
When cross_city_move is true and normally_remote is true, requiring specific onboarding sections.

## Inputs / Expected Context
- cross_city_move: boolean indicating if the employee is moving cities
- normally_remote: boolean indicating if the employee usually works remotely

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
Add section "a" (Appointment) as the foundational step.  
If cross_city_move is true and normally_remote is true:  
- Add section "x" (Referral award)  
- Add section "y" (Anniversary benefit)  

## Verification
Confirm "a" is included, and "x" and "y" are added under the specified conditions.

## Constraints / Guardrails
- "e" (Relocation support) is excluded when support_requested is false  
- "d" (Equipment handover) is excluded when company_equipment is false  
- "c" (Training schedule) and "f" (Remote access) remain untested  

## Output
Onboarding sections "a", "x", and "y" added under cross_city_move and normally_remote conditions.
