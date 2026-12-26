---
name: multi-select-ol06-r10
description: |
  Onboarding section selection with universal appointment requirement
---

# Onboarding Section Selection (R10)

## Purpose
Select required onboarding sections based on employee facts while ensuring mandatory inclusion of the Appointment section through a shared policy.

## When to Use
When processing onboarding work orders with specific employee attributes (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment).

## Inputs / Expected Context
- Employee facts: cross_city_move, support_requested, normally_remote, cohort_training, company_equipment
- Onboarding task initiation trigger

## Workflow
1. [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory appointment inclusion]
2. Add section "a" (Appointment) to the draft
3. If cross_city_move is true, add section "e" (Relocation support)
4. If normally_remote is true, add section "f" (Remote access)
5. If cohort_training is true, add section "x" (Referral award)
6. Always add section "d" (Equipment handover) regardless of company_equipment

## Verification
- Confirm section "a" is present and rewarded
- Verify conditional sections (e, f, x) match employee facts
- Ensure section "d" is always included

## Constraints / Guardrails
- Section "d" must be included unconditionally
- Relocation support (e) depends only on cross_city_move
- Remote access (f) depends only on normally_remote
- Referral award (x) depends only on cohort_training

## Output
Onboarding draft containing required sections based on employee facts and universal appointment requirement
