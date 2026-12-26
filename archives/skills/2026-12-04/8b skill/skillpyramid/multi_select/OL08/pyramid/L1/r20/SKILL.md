---
name: multi-select-ol08-r20
description: |
  Generates onboarding letters with mandatory sections and attribute-driven conditional sections
---

# Multi-Select Onboarding Letter Rule 20

## Purpose
Creates onboarding letters with foundational mandatory sections and conditional sections based on employee attributes.

## When to Use
When generating letters for employees requiring mandatory sections (a/b) and potential conditional sections (c/e/f) based on specific attributes.

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- cohort_training status
- cross_city_move status
- normally_remote status
- company_equipment status
- support_requested status

## Workflow
[reuse skill: always-required-sections | when: foundational sections needed | provides: mandatory sections a and b]
1. Write section "a" with position and start date fields
2. Write section "b" with contact name and email fields
3. Write section "c" (Training Session) if `cohort_training` is true
4. Write section "e" (Relocation Contact/Deadline) if `cross_city_move` is true
5. Write section "f" (Access Slot) if `normally_remote` is true

## Verification
Confirm:
- Sections a and b are present via reuse with correct fields
- Conditional sections c, e, f appear only when their respective attributes are true
- No duplicate sections
- All fields match reference data

## Constraints / Guardrails
- Reuse reference must be included exactly once
- Conditional sections follow policy's "at most two attributes" rule
- No section may appear unless explicitly triggered by attribute conditions

## Output
Complete onboarding letter with mandatory sections a/b and conditional sections c/e/f based on employee attributes
