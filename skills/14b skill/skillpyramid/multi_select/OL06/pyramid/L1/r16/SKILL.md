---
name: multi-select-ol06-r16
description: |
  Provisional Skill for Onboarding Section Selection
---

# Onboarding Section Selection Logic

## Purpose
Select required onboarding sections based on employee facts and policy rules, with mandatory inclusion of Appointment (a) via universal-appointment-requirement

## When to Use
When processing onboarding work orders requiring section selection based on employee-specific conditions

## Inputs / Expected Context
- Employee facts: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
- Catalog of available sections: a-f, x-y

## Workflow
[reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory inclusion of Appointment (a)]

1. If `cohort_training` is true, add section "c" (Training schedule)
2. If `company_equipment` is true, add section "d" (Equipment handover)
3. Do not add sections "x" (Referral award) or "y" (Anniversary benefit) as they are unrelated to provided facts
4. Avoid adding sections "e" (Relocation support) or "f" (Remote access) unless explicitly tied to confirmed policy conditions

## Verification
- Confirm "a" is present and rewarded
- Confirm "c" and "d" are added if respective facts are true
- Ensure "x" and "y" are excluded

## Constraints / Guardrails
- Only add sections with confirmed policy requirements
- Do not assume dependencies between facts and sections
- Avoid speculative inclusions based on inconclusive evidence

## Output
Onboarding draft containing only required sections based on verified facts and policy rules
