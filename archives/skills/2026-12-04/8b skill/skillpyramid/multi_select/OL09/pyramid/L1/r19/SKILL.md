---
name: multi-select-ol09-r19
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Reuse
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules  
## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, delegating foundational sections to a reusable skill.

## When to Use
- When generating an onboarding letter with conditional section requirements.
- After reusing the always-required-sections-a-b skill for mandatory sections.

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `company_equipment`, `support_requested`, `cross_city_move`, `normally_remote`.
- Reference data for all sections, including conditional ones.

## Workflow
1. [reuse skill: always-required-sections-a-b | when: foundational sections required | provides: Position & Start Date, Contact Name & Email]
2. If `cohort_training` is true, write section "c" (Training Session & Date).
3. If `company_equipment` is true or `support_requested` is true, write section "d" (Handover Method & Date).
4. For other sections, include based on attribute combinations not covered by the shared parts.

## Verification
- Confirm sections a and b are delegated via reuse, with no duplicate entries.
- Validate conditional sections c and d appear only when their triggers are true.
- Ensure all fields match reference data for correctness.

## Constraints / Guardrails
- Cannot include sections a or b without using the reuse reference.
- Conditional sections must follow exact attribute rules; no exceptions.
- Duplicates or missing sections invalidate the draft.

## Output
- A completed onboarding letter with mandatory sections a and b delegated, and conditional sections c/d included based on employee attributes.
