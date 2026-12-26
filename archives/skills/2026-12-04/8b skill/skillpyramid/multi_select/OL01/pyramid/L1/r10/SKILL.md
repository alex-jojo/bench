---
name: multi-select-ol01-r10
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Mandatory Sections Delegation
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in onboarding letters based on employee attributes, delegating foundational sections to a reusable skill.

## When to Use
- When generating an onboarding letter with conditional section inclusion
- After ensuring mandatory sections are handled by a dedicated skill

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`
- Reference data for all sections

## Workflow
1. [reuse skill: position-start-date-contact-details | when: always | provides: position/start_date and contact details]
2. If `cross_city_move` and `support_requested` are true, include Section e (relocation details)
3. If `normally_remote` is true, include Section f (access slot)
4. Exclude Section c (training details) when `cohort_training` is false

## Verification
- Confirm mandatory sections are included via reuse reference
- Validate conditional sections match attribute values
- Ensure no duplicate or missing sections

## Constraints / Guardrails
- Cannot modify mandatory sections logic - must use delegated skill
- Conditional rules must follow exact attribute combinations
- No changes to reference data structure

## Output
- Onboarding letter with mandatory sections handled by reusable skill and conditional sections based on employee attributes
