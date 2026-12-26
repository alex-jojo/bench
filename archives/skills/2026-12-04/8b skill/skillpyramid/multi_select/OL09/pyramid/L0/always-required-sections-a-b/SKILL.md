---
name: always-required-sections-a-b
description: |
  Provides the foundational sections (Position & Start Date, Contact Name & Email) that are universally mandatory in all onboarding letters.
---

# Always Required Sections (Position & Start Date, Contact Name & Email)

## Purpose
Ensures the inclusion of mandatory sections a and b in every onboarding letter, regardless of employee attributes.

## When to Use
- When generating an onboarding letter for any employee, as these sections are always required.

## Inputs / Expected Context
- Employee's position and start date (for section a).
- Employee's contact name and email (for section b).

## Workflow
[reuse skill: always-required-sections-a-b | when: onboarding letter required | provides: position/start date, contact info]
1. Write section "a" (Position & Start Date) with the employee's role and start date.
2. Write section "b" (Contact Name & Email) with the employee's full name and contact information.
3. Ensure both sections appear exactly once with correct field values.

## Verification
- Confirm sections "a" and "b" are present in the draft with accurate data.
- Validate no duplicates or missing sections.

## Constraints / Guardrails
- Sections must be included exactly once; duplicates invalidate the draft.
- Field values must match the reference data for correctness.

## Output
- A completed onboarding letter containing sections a and b with accurate, unambiguous details.
