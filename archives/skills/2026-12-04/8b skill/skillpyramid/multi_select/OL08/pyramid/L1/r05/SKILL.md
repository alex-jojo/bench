---
name: multi-select-ol08-r05
description: |
  Determines onboarding letter sections based on employee attributes, reusing foundational sections for all employees
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules

## Purpose
Evaluates employee attributes to determine required sections for onboarding letters, reusing foundational sections for all employees.

## When to Use
When generating an onboarding letter, evaluate employee attributes to determine required sections. Always include sections a and b through reuse.

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- cohort_training (true/false)
- cross_city_move (true/false)
- company_equipment (true/false)
- normally_remote (true/false)
- support_requested (true/false)

## Workflow
1. [reuse skill: always-required-sections | when: foundational sections needed | provides: mandatory sections a and b]
2. If cohort_training = true, write section "c" with training_session and training_date fields
3. If cross_city_move = true, write section "d" with relocation_contact and relocation_deadline fields
4. If company_equipment = true, write section "e" with benefit_name and referral_code fields
5. If normally_remote = true, write section "f" with access_slot fields
6. If support_requested = true, write section "g" with relocation_support and handover_details fields

## Verification
Confirm:
- Sections a and b are included via reuse with correct fields
- Conditional sections (c, d, e, f, g) are present when attributes are true
- No duplicate sections
- All fields match reference data

## Constraints / Guardrails
- Reuse exactly one copy of always-required-sections
- Conditional sections must follow attribute rules
- No section may be written without proper attribute trigger
- Fields must match reference data exactly

## Output
Onboarding letter with mandatory sections a and b from foundational skill, plus conditional sections based on employee attributes
