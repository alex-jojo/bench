---
name: multi-select-ol09-r07
description: |
  Section Inclusion Rules Based on Employee Attributes with Reuse of Always Required Sections
---

# Section Inclusion Rules Based on Employee Attributes

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, delegating always-required sections to a reusable skill.

## When to Use
- When generating an onboarding letter for an employee with specific attributes affecting section inclusion.

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `cross_city_move`, `support_requested`, `company_equipment`, `normally_remote`.
- Reference data for conditional sections (c, d, e).

## Workflow
[reuse skill: always-required-sections-a-b | when: letter generation | provides: Position & Start Date, Contact Name & Email]
1. If `cohort_training` is true, write section "c" (Training Session, Date).
2. If `cross_city_move` or `support_requested` is true, write section "d" (Handover Method, Date).
3. If `cross_city_move` is true, write section "e" (Relocation Contact, Deadline).
4. Ensure all sections appear exactly once with correct field values.

## Verification
- Confirm sections "a" and "b" are delegated via reuse, and conditional sections (c, d, e) are included based on attributes.
- Validate no duplicates or missing sections.

## Constraints / Guardrails
- Always-required sections (a, b) must be delegated exactly once.
- Conditional sections depend only on specified attributes; no other attributes may trigger them.
- Field values must match reference data for correctness.

## Output
- A completed onboarding letter with mandatory sections a/b and conditional sections c/d/e as required by employee attributes.
