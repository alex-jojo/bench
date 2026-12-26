---
name: multi-select-ol09-r08
description: |
  Onboarding Letter Section Inclusion Rules with Reused Foundations
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, reusing foundational sections for all cases.

## When to Use
- When generating an onboarding letter for an employee with known attributes (normally_remote, cohort_training, etc.)
- After delegating mandatory sections to the always-required-sections-a-b skill

## Inputs / Expected Context
- Employee's position and start date (for section a)
- Employee's contact name and email (for section b)
- Boolean flags: normally_remote, cohort_training, cross_city_move, support_requested, company_equipment

## Workflow
1. [reuse skill: always-required-sections-a-b | when: always | provides: Position & Start Date, Contact Name & Email]
2. If `cohort_training` is true, write section "C" (Training) with the employee's training details
3. If `cross_city_move` is true and `support_requested` is true, write section "D" (Relocation Support) with relocation details
4. If `company_equipment` is true, write section "E" (Equipment) with equipment details

## Verification
- Confirm sections a and b are present via reuse with correct data
- Validate section C appears exactly once when `cohort_training` is true
- Ensure sections D and E appear only when their respective conditions are met
- Check for no duplicate sections or missing required elements

## Constraints / Guardrails
- Sections a and b must be included exactly once through reuse
- Section C is conditional on `cohort_training` being true
- Sections D and E are conditional on both their specific flags
- No section may appear more than once in the draft

## Output
- A completed onboarding letter containing:
  - Mandatory sections a and b (Position & Start Date, Contact Name & Email)
  - Conditional sections C, D, and E as appropriate
