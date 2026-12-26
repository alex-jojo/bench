---
name: multi-select-ol08-r03
description: |
  Determines onboarding letter sections using shared foundational skill and task-specific conditions
---

# Onboarding Section Inclusion Rules
## Purpose
Includes mandatory foundational sections from a shared skill and conditionally adds task-specific sections based on employee attributes.

## When to Use
When generating onboarding letters that require both universal foundational sections and attribute-based conditional sections.

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- support_requested status
- company_equipment status
- cross_city_move status

## Workflow
[reuse skill: always-required-sections | when: foundational sections needed | provides: position/start date and contact info]
1. If `support_requested: true`, include section "e" (Relocation Contact & Deadline)
2. Include section "c" (Equipment Info) if `company_equipment: true`
3. Include section "d" (Move Details) if `cross_city_move: true` and `support_requested: true`

## Verification
Confirm:
- Always-required-sections skill's sections "a" and "b" are present with correct values
- Section "e" appears when `support_requested: true`
- Sections "c" and "d" appear under their respective attribute conditions
- No duplicate sections exist in the draft

## Constraints / Guardrails
- Cannot include sections "a" or "b" without using the shared skill
- Must follow attribute-based rules for conditional sections
- No duplicate sections allowed in the draft
- Conditional sections must only appear when their trigger conditions are met

## Output
Onboarding letter with mandatory foundational sections and conditionally included task-specific sections
