---
name: onboarding-section-selection-r12
description: |
  Determines required onboarding sections using reusable appointment skill
---

# Onboarding Section Selection Rules

## Purpose
Determines required sections for onboarding workflows using reusable capabilities.

## When to Use
For onboarding workflows requiring section selection based on employee attributes.

## Inputs / Expected Context
- Employee attributes: cohort_training, support_requested, normally_remote, company_equipment, cross_city_move
- Onboarding request for new employee

## Workflow
[reuse skill: appointment-required | when: all onboarding workflows | provides: mandatory appointment]
1. Add section "e" (Relocation support) if `support_requested` is true
2. Add section "f" (Remote access) when `cohort_training` is true despite `normally_remote` being false
3. Add section "d" (Equipment handover) when `support_requested` is true or `company_equipment` is false

## Verification
Confirm section "a" (Appointment) is present via reuse reference and sections "e", "f", and "d" are added based on attribute conditions.

## Constraints / Guardrails
- Must follow specific attribute-based triggers for section requirements
- No exceptions for mandatory appointment section

## Output
Onboarding draft with mandatory appointment (a) via appointment-required and sections e/f/d based on employee attributes
