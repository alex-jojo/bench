---
name: multi-select-ol09-r11
description: |
  Manages conditional section inclusion while delegating mandatory sections to a shared skill.
---

# Conditional Section Inclusion

## Purpose
Handles dynamic section requirements based on employee attributes while delegating universal sections to a shared skill.

## When to Use
- When generating an onboarding letter with attribute-dependent sections (cross_city_move, normally_remote, etc.).
- After ensuring mandatory sections (a and b) are handled by the shared skill.

## Inputs / Expected Context
- Employee attributes: cross_city_move, normally_remote, cohort_training, company_equipment, support_requested.
- Reference data for attribute-dependent sections.

## Workflow
[reuse skill: always-required-sections-a-b | when: foundational data required | provides: Position & Start Date, Contact Name & Email]
1. Evaluate employee attributes to determine conditional sections:
   - If cross_city_move is true: include relocation support section.
   - If normally_remote is true: include remote setup guidelines.
   - If cohort_training is true: include training schedule section.
   - If company_equipment is true: include equipment checklist.
   - If support_requested is true: include relocation support details.
2. Write each conditional section exactly once with correct field values.
3. Validate no duplicates across all sections (including shared sections).

## Verification
- Confirm shared sections (a and b) are present via reuse reference.
- Ensure conditional sections are included based on attribute values.
- Validate all sections appear exactly once with accurate data.

## Constraints / Guardrails
- Cannot duplicate any section (including shared sections).
- Attribute-dependent sections must be conditionally included.
- Shared sections (a and b) must be handled by the designated skill.

## Output
- A completed onboarding letter with mandatory sections (a and b) and conditional sections based on employee attributes.
