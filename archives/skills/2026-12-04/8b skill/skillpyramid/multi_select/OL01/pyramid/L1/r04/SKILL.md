---
name: conditional-sections-inclusion
description: |
  Manages onboarding section inclusion based on employee attributes with reuse of mandatory sections
---

# Conditional Sections Inclusion

## Purpose
Determines which optional sections to include in an onboarding letter based on employee attributes while reusing mandatory sections from a shared skill.

## When to Use
- When generating an onboarding letter with attribute-dependent sections
- After reusing the mandatory sections skill for foundational information

## Inputs / Expected Context
- Employee attributes: cohort_training, normally_remote
- Reference data for conditional sections (training session, access slot)

## Workflow
[reuse skill: position-start-date-contact-details | when: generating onboarding letter | provides: position, start date, contact details]
- If `cohort_training` is true, include Section "c" with training session and date from reference
- If `normally_remote` is true, include Section "f" with access slot from reference

## Verification
- Confirm mandatory sections "a" and "b" are included via reuse
- Validate conditional sections "c" and "f" match attribute-based rules
- Ensure field values align with reference data

## Constraints / Guardrails
- Always reuse "position-start-date-contact-details" for sections "a" and "b"
- Conditional sections "c" and "f" must follow attribute-based inclusion rules
- Field values must match reference data exactly
- Do not add sections outside of "c" and "f" for conditional inclusion

## Output
- A completed onboarding letter containing the mandatory sections "a" and "b" with correct field values, plus conditional sections "c" and/or "f" based on employee attributes
