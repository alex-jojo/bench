---
name: multi-select-ol09-r05
description: |
  Provisional Skill: Section Inclusion Based on Attribute Combinations
---

# Provisional Skill: Section Inclusion Based on Attribute Combinations

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, delegating foundational sections to a reusable skill.

## When to Use
- When generating an onboarding letter with conditional section inclusion based on employee attributes.

## Inputs / Expected Context
- Employee attributes: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote.
- Reference data for all sections, including always-required sections a and b.

## Workflow
[reuse skill: always-required-sections-a-b | when: always required | provides: Position & Start Date, Contact Name & Email]
1. If cross_city_move is true and support_requested is true, write section "e" (Relocation Contact & Deadline) with the employee's relocation contact and deadline.
2. If cohort_training is true, write section "d" (Training Details) with the training program and schedule.
3. If company_equipment is true, write section "c" (Equipment Details) with the issued equipment list.
4. If normally_remote is true, write section "f" (Remote Work Setup) with the remote work guidelines.

## Verification
- Confirm sections a and b are present via reuse reference with correct data.
- Validate conditional sections (e, d, c, f) are included exactly once when their triggers are true.
- Ensure no duplicates or missing sections in the draft.

## Constraints / Guardrails
- Reuse reference for sections a and b must be included exactly once.
- Conditional sections must only appear when their respective attributes are true.
- Field values must match reference data for correctness.

## Output
- A completed onboarding letter with mandatory sections a and b, plus conditional sections e, d, c, or f based on employee attributes.
