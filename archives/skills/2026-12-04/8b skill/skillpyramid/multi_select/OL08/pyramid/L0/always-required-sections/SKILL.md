---
name: always-required-sections
description: |
  Provides foundational sections for all onboarding letters
---

# Always Required Sections

## Purpose
Ensures inclusion of mandatory sections for every employee onboarding letter.

## When to Use
Always required for all employees, regardless of attributes.

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address

## Workflow
[reuse skill: always-required-sections | when: foundational sections needed | provides: mandatory sections a and b]
1. Write section "a" with position and start date fields
2. Write section "b" with contact name and email fields

## Verification
Confirm both sections are present with correct field values in the draft.

## Constraints / Guardrails
- Sections must be included exactly once
- Field values must match reference data
- No conditional logic applies to these sections

## Output
Complete onboarding letter foundation with mandatory sections a and b
