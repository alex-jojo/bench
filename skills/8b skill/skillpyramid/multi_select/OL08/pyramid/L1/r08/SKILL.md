---
name: multi-select-ol08-r08
description: |
  Determines onboarding letter sections based on employee attributes while reusing foundational sections
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules  

## Purpose
Determines which sections to include in onboarding letters based on employee attributes, reusing foundational sections for all employees.

## When to Use
When generating onboarding letters with conditional sections, reusing mandatory sections for all employees.

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- cross_city_move status
- support_requested status
- normally_remote status

## Workflow
[reuse skill: always-required-sections | when: employee onboarding | provides: position/start date and contact info]
1. If `cross_city_move` is true, include section D (`handover_method`, `handover_date`)
2. If `support_requested` is true, include section E (`relocation_contact`, `relocation_deadline`)
3. If `normally_remote` is true, include section F (`access_slot`)

## Verification
Confirm:
- Sections a (position/start date) and b (contact info) are present via reuse
- Conditional sections D, E, F appear only when their respective attributes are true
- No duplicate sections exist in the draft

## Constraints / Guardrails
- Reused sections a and b must appear exactly once
- Conditional sections may only appear when their trigger attributes are true
- No overlapping section dependencies allowed

## Output
Onboarding letter with mandatory sections a and b, plus conditional sections D, E, F based on employee attributes
