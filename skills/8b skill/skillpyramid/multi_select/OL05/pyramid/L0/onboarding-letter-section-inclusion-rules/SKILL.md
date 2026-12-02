---
name: onboarding-letter-section-inclusion-rules
description: |
  Defines rules for including sections in onboarding letters based on employee attributes like cross_city_move, normally_remote, and support_requested.
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections must be included in an onboarding letter based on employee attributes and work order data.

## When to Use
- When generating an onboarding letter for a new employee
- When evaluating section inclusion based on attribute values

## Inputs / Expected Context
- `cross_city_move` (boolean): Indicates if the employee is relocating
- `normally_remote` (boolean): Indicates if the employee works remotely
- `support_requested` (boolean): Indicates if relocation support is requested
- `company_equipment` (boolean): Indicates if the company provides equipment
- `cohort_training` (boolean): Indicates if cohort training is required
- `contact_name` (string): Contact information for the employee

## Workflow
1. **Section "a" (Position & Start Date):** Always required. Must be included in every letter.
2. **Section "b" (Contact Name & Email):** Always required. Must be included in every letter.
3. [reuse skill: multi-select-ol05-r02 | when: cross_city_move, company_equipment, normally_remote, support_requested | provides: conditional section inclusion for d, f, and other attributes]
4. **Section "c" (Training Session & Date):** Required if `cohort_training` is true.
5. **Section "e" (Relocation Contact & Deadline):** Required only if both `cross_city_move` and `support_requested` are true.

## Verification
- Confirm all required sections are included in the draft
- Ensure no unneeded sections (e.g., "x") are added
- Validate that conditional rules match attribute values

## Constraints / Guardrails
- Sections must be unique in the draft; duplicates are rejected
- Rules apply to up to two attributes per section
- Unresolved conditions (e.g., section "e" dependency on `normally_remote`) require further testing

## Output
- A letter containing exactly the required sections with correct fields
- No unneeded sections or duplicate entries
