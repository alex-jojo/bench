---
name: multi-select-ol08-r06
description: |
  Onboarding Letter Section Inclusion with Conditional Additions
---

# Onboarding Letter Section Inclusion with Conditional Additions

## Purpose
Generates onboarding letters by conditionally adding task-specific content while reusing foundational mandatory sections.

## When to Use
When creating onboarding letters for employees with varying attributes (remote status, relocation needs, etc.).

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- cross_city_move flag
- normally_remote flag
- support_requested flag
- company_equipment flag

## Workflow
[reuse skill: always-required-sections | when: foundational sections needed | provides: mandatory sections a and b]
1. If `cross_city_move` is false, write section d with handover method and date
2. If `normally_remote` is true, write section f with access slot details

## Verification
Confirm:
- Sections a and b are present via reuse with correct fields
- Section d exists when `cross_city_move` is false
- Section f exists when `normally_remote` is true

## Constraints / Guardrails
- Sections a and b must be included exactly once through reuse
- Conditional sections (d, f) only appear when their flags are true
- No duplicate sections allowed
- Field values must match reference data

## Output
Complete onboarding letter with mandatory sections and conditional task-specific content
