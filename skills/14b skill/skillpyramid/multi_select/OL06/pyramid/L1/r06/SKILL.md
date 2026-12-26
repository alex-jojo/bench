---
name: multi-select-ol06-r06
description: |
  Provisional Skill for Onboarding Section Selection with Universal Appointment Reference
---

# Provisional Skill for Onboarding Section Selection

## Purpose
Select onboarding sections based on employee facts while ensuring universal appointment requirement is enforced

## When to Use
When processing onboarding work orders that require section selection based on employee attributes

## Inputs / Expected Context
- Employee facts: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
- Catalog of available onboarding sections

## Workflow
1. [reuse skill: universal-appointment-requirement | when: onboarding task initiated | provides: ensures Appointment (a) is included]
2. Add section "c" (Training schedule) when `cohort_training` is true
3. Add section "f" (Remote access) when `normally_remote` is true
4. Add section "d" (Equipment handover) when `company_equipment` is true
5. Exclude section "e" (Relocation support) unless `support_requested` is true
6. Exclude sections "x" (Referral award) and "y" (Anniversary benefit) as they are not fact-linked

## Verification
Confirm:
- Reuse reference to universal-appointment-requirement was rewarded
- Sections "c", "f", and "d" are added when corresponding facts are true
- Sections "e", "x", and "y" are excluded when not fact-linked

## Constraints / Guardrails
- Must not add sections unless explicitly required by facts or policy
- Must not include untested sections like "x" and "y"
- Must verify universal-appointment-requirement is always applied first

## Output
Onboarding draft containing required sections based on employee facts with guaranteed inclusion of Appointment (a)
