---
name: multi-select-ol08-r14
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Shared Parts
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules

## Purpose
Determines required sections for onboarding letters while reusing foundational mandatory sections from a shared skill.

## When to Use
When generating onboarding letters for employees with attribute-based section requirements.

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- cross_city_move status
- support_requested status
- normally_remote status

## Workflow
1. [reuse skill: always-required-sections | when: letter foundation | provides: mandatory sections a and b]
2. If `cross_city_move` is true, write section D with `handover_method` and `handover_date`
3. If `support_requested` is true, write section C with `relocation_support_type` and `support_budget`
4. If `normally_remote` is true, write section F with `remote_work_setup` and `vpn_access`

## Verification
Confirm:
- Sections a and b are included via reuse
- Conditional sections (C, D, F) are present when attributes trigger them
- All fields match reference data exactly

## Constraints / Guardrails
- Only include sections explicitly triggered by attribute values
- Reuse reference must be used for foundational sections
- No duplicate sections allowed in the draft

## Output
Onboarding letter with mandatory sections a and b, plus attribute-triggered sections as needed
