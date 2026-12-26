---
name: multi-select-ol09-r01
description: |
  Defines conditional section inclusion rules for onboarding letters based on employee attributes, reusing foundational sections from always-required-sections-a-b
---

# Multi-Select Onboarding Letter Section Inclusion Rules (R01)

## Purpose
Determines which conditional sections (e, f, etc.) should be included in onboarding letters based on employee attributes, while reusing foundational sections a and b from always-required-sections-a-b.

## When to Use
- When generating an onboarding letter and evaluating conditional section requirements
- When `cross_city_move` or `normally_remote` attributes are present

## Inputs / Expected Context
- Employee's attributes: `cross_city_move`, `normally_remote`, `cohort_training`, `company_equipment`, `support_requested`
- Reference data for conditional sections (e, f, etc.)

## Workflow
[reuse skill: always-required-sections-a-b | when: foundational sections required | provides: Position & Start Date, Contact Name & Email]
1. Evaluate `cross_city_move`: If true, include section "e" (Relocation Contact & Deadline)
2. Evaluate `normally_remote`: If true, include section "f" (Access Slot)
3. For other sections (c, d, g, h), check attribute combinations (up to two attributes) as per policy
4. Ensure all sections are written with exact field values from reference data

## Verification
- Confirm sections a and b are included via reuse with correct fields
- Validate conditional sections e and f appear only when their respective attributes are true
- Ensure no duplicates and all required fields match reference data

## Constraints / Guardrails
- Sections a and b must always be included via the shared skill
- Conditional sections may only appear if their attribute conditions are met
- Field values must exactly match reference data to pass verification

## Output
- Onboarding letter containing mandatory sections a and b, plus conditional sections e and f when applicable
