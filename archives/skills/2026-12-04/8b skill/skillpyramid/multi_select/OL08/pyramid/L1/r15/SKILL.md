---
name: multi-select-ol08-r15
description: |
  Provisional Skill: Avoid Duplicate Sections in Onboarding Letters
---

# Provisional Skill: Avoid Duplicate Sections in Onboarding Letters  
## Purpose
Ensures inclusion of mandatory sections for every employee onboarding letter while preventing duplicate entries.

## When to Use
Always required for all employees, regardless of attributes.  

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- attribute values (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)

## Workflow
1. [reuse skill: always-required-sections | when: employee onboarding | provides: mandatory sections a and b]
2. Evaluate attribute values to determine required sections c–f
3. Write sections c–f only if their corresponding attributes are true
4. Verify all sections are unique and fields match reference data

## Verification
Confirm:
- Sections a and b are present via reused skill
- Sections c–f are included exactly once when attributes trigger them
- No duplicate section entries exist in the draft

## Constraints / Guardrails
- Sections must be included exactly once
- Field values must match reference data
- No conditional logic applies to sections a and b
- Attribute-based sections (c–f) must follow policy rules

## Output
Complete onboarding letter with mandatory sections a and b, and conditional sections c–f as required
