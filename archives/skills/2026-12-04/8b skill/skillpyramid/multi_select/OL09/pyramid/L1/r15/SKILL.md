---
name: multi-select-ol09-r15
description: |
  Determines onboarding letter sections based on employee attributes, reusing foundational sections from always-required-sections-a-b
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Includes conditional sections in onboarding letters based on employee attributes while reusing mandatory sections from a shared skill.

## When to Use
- When generating an onboarding letter with attribute-dependent section inclusion.
- After incorporating foundational sections from always-required-sections-a-b.

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `normally_remote`, `cross_city_move`, `support_requested`, `company_equipment`.
- Reference data for conditional sections (c, d, f, e, g).

## Workflow
[reuse skill: always-required-sections-a-b | when: letter generation | provides: Position & Start Date, Contact Info]
1. If `cohort_training: true`, write section "c" (Training Details) with `training_session` and `training_date`.
2. If `normally_remote: true`, write section "f" (Access Slot) with `access_slot`.
3. If `cross_city_move: false`, write section "d" (Handover Details) with `handover_method` and `handover_date`.
4. If `support_requested: true` and `cross_city_move: true`, write section "e" (Relocation Support) with `support_type`.
5. If `company_equipment: true`, write section "g" (Equipment) with `equipment_list`.

## Verification
- Confirm sections a and b are included via reuse with correct values.
- Validate conditional sections (c, d, f, e, g) appear exactly once when their flags are true.
- Ensure no duplicates or missing sections in the draft.

## Constraints / Guardrails
- Reuse reference must appear before conditional logic.
- Conditional sections must follow exact flag dependencies.
- Field values must match reference data for correctness.

## Output
- A completed onboarding letter with mandatory sections a/b and conditional sections based on employee attributes.
