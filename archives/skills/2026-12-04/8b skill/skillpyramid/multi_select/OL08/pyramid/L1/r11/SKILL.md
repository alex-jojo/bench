---
name: multi-select-ol08-r11
description: |
  Manages conditional onboarding letter sections with shared foundation
---

# Conditional Onboarding Letter Sections

## Purpose
Handles task-specific sections in onboarding letters while reusing foundational elements.

## When to Use
When creating onboarding letters with conditional sections based on employee attributes.

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- cohort_training status
- cross_city_move status
- support_requested status
- normally_remote status
- access_slot value

## Workflow
[reuse skill: always-required-sections | when: foundational sections needed | provides: position/start date and contact info]

1. If `cohort_training: true`, write section "c" with training session and date fields
2. If `cross_city_move: true`, write section "e" with relocation contact and deadline fields
3. If `normally_remote: false`, write section "f" with access slot fields
4. If `support_requested: true` and `cross_city_move: false`, write section "d" with relocation support details

## Verification
Confirm:
- Sections a and b are provided by the reused skill
- Conditional sections (c, e, f, d) appear only when their attributes are true
- No duplicate sections exist in the draft

## Constraints / Guardrails
- Must use the always-required-sections skill for foundational elements
- Conditional sections follow exact attribute triggers
- No section may appear more than once
- Attribute values must match reference data exactly

## Output
Onboarding letter with mandatory sections a and b, plus conditional sections based on employee attributes
