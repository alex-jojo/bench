---
name: multi-select-ol12-r12
description: |
  Determines required onboarding sections based on employee attributes with mandatory appointment inclusion
---

# Onboarding Section Selector

## Purpose
Identifies required onboarding sections using employee attributes while ensuring mandatory appointment inclusion through reuse.

## When to Use
- When selecting onboarding sections for new employees
- As part of automated onboarding workflow setup

## Inputs / Expected Context
- Employee attributes: cross_city_move, support_requested, cohort_training, company_equipment, normally_remote
- Onboarding workflow context

## Workflow
1. [reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]
2. [reuse skill: onboarding-contact | when: onboarding workflow | provides: b (Onboarding contact)]
3. Evaluate conditional requirements:
   - If company_equipment = true → add d (Equipment handover)
   - If cohort_training = true → add c (Training schedule)
   - If support_requested = true and cross_city_move = true → add e (Relocation support)
   - If normally_remote = true → add f (Remote access)
4. Exclude x (Referral award) and y (Anniversary benefit) as untested

## Verification
- Confirm mandatory sections a and b are present
- Validate conditional sections match attribute values
- Ensure no untested sections are included

## Constraints / Guardrails
- Cannot override mandatory section a
- Conditional sections must align with explicit policy rules
- Untested sections (x, y) must be excluded

## Output
- Complete set of required onboarding sections with mandatory appointment inclusion
