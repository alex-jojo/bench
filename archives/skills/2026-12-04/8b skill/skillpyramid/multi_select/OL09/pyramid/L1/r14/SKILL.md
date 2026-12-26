---
name: multi-select-ol09-r14
description: |
  Onboarding Letter Section Inclusion Rules with Reused Foundational Sections
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, delegating mandatory sections to a reusable skill.

## When to Use
- When generating an onboarding letter for an employee with attributes like `company_equipment`, `support_requested`, etc.
- After reusing the always-required-sections-a-b skill for foundational sections.

## Inputs / Expected Context
- Employee attributes: `company_equipment`, `support_requested`, `cross_city_move`, `normally_remote`.
- Employee's position, start date, contact name, and email (handled by reused skill).

## Workflow
1. [reuse skill: always-required-sections-a-b | when: foundational data available | provides: Position & Start Date, Contact Name & Email]
2. If `company_equipment` is true, write section "d" (Handover Method & Date).
3. If `support_requested` is true and `cross_city_move` is true, write section "e" (Relocation Support).
4. For other attributes, evaluate section inclusion based on policy.

## Verification
- Confirm foundational sections are delegated via reuse reference.
- Validate conditional sections (d, e) are included based on attribute values.
- Ensure no duplicates or missing required sections.

## Constraints / Guardrails
- Must reuse always-required-sections-a-b for sections a and b.
- Conditional sections depend on specific attribute combinations.
- Avoid adding sections not covered by policy rules.

## Output
- A completed onboarding letter with mandatory sections a and b, and conditional sections d/e as applicable.
