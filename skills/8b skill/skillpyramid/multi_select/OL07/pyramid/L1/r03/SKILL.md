---
name: onboarding-section-selection-with-appointment
description: |
  Selects required onboarding sections including a mandatory appointment via appointment-required skill
---

# Onboarding Section Selection with Appointment

## Purpose
Selects required onboarding sections including a mandatory appointment for all new hires.

## When to Use
When processing an onboarding work order with employee attributes.

## Inputs / Expected Context
- Employee attributes: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
- Onboarding work order details

## Workflow
[reuse skill: appointment-required | when: onboarding workflow | provides: mandatory appointment]
1. Add "d" (Equipment handover) if `company_equipment` is true
2. Add "e" (Relocation support) if `support_requested` is true
3. Add "f" (Remote access) if `normally_remote` is true
4. Exclude "c" (Training schedule) when `cohort_training` is false
5. Do not include "x" (Referral award) or "y" (Anniversary benefit) as they have no policy linkage

## Verification
Confirm section "a" (Appointment) is included via reuse reference and other sections match attribute conditions.

## Constraints / Guardrails
- Must always include appointment section through reuse
- Equipment, relocation, and remote access sections depend on specific attributes
- Training schedule is excluded when cohort training is false

## Output
Onboarding draft with mandatory appointment and attribute-dependent sections
