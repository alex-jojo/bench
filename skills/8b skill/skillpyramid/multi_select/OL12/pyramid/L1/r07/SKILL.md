---
name: multi-select-ol12-r07
description: |
  Manages conditional section inclusion in onboarding letters while reusing mandatory sections from a shared skill
---

# Multi-Select Onboarding Letter Section Inclusion (R07)

## Purpose
Handles conditional section inclusion in onboarding letters by reusing mandatory sections from a shared skill and applying attribute-based logic for optional sections.

## When to Use
When generating an onboarding letter that requires conditional sections based on employee attributes, while always including foundational mandatory sections.

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`
- Reference data for all sections

## Workflow
[reuse skill: always-required-sections | when: base structure required | provides: Position & Start Date, Contact Information]

1. Include Section "d" (Handover Method & Date) if `company_equipment` is true
2. Include Section "e" (Relocation Contact & Deadline) if `support_requested` is true
3. Exclude Section "c" (Training Details) when `cohort_training` is false
4. Exclude Section "f" (Remote Work Details) when `normally_remote` is false

## Verification
Confirm:
- Mandatory sections (a/b) are present via reuse
- Conditional sections (d/e) appear when their respective attributes are true
- Excluded sections (c/f) are absent when their conditions are false

## Constraints / Guardrails
- Depends on shared skill "always-required-sections" for foundational sections
- Conditional logic depends on up to two attributes per section
- Cannot modify the shared skill "always-required-sections"

## Output
A complete onboarding letter containing:
- Mandatory Position & Start Date (a)
- Mandatory Contact Information (b)
- Conditional sections based on employee attributes
