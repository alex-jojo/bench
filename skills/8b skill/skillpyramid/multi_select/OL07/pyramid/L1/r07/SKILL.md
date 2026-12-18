---
name: onboarding-section-selection
description: |
  Selects onboarding sections based on employee attributes using reusable components
---

# Onboarding Section Selection

## Purpose
Determines required onboarding sections using reusable components for consistency and policy adherence.

## When to Use
When selecting onboarding sections for new hires based on employee attributes.

## Inputs / Expected Context
- Employee attributes: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote

## Workflow
[reuse skill: appointment-required | when: onboarding | provides: mandatory appointment]

1. Add section "d" (Equipment Handover) when `company_equipment` is true
2. Add section "e" (Relocation Support) when `cross_city_move` and `support_requested` are both true
3. Add section "c" (Training Schedule) when `cohort_training` is true

## Verification
Confirm sections "c", "d", and "e" are added based on attribute values. Section "a" is guaranteed by the reused skill.

## Constraints / Guardrails
- Must use the appointment-required skill for mandatory section "a"
- Only add sections "c", "d", and "e" based on explicit policy rules
- Do not include sections "f" (Remote Access) or "y" (Anniversary Benefit) under any circumstances

## Output
Onboarding draft containing mandatory appointment (a) and conditionally required sections c, d, and e
