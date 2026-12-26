---
name: multi-select-ol12-r09
description: |
  Onboarding Section Rules with Reused Foundational Sections
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, delegating mandatory sections to a reusable skill.

## When to Use
When generating an onboarding letter for an employee with attributes that determine conditional section inclusion.

## Inputs / Expected Context
- Employee's position and start date (handled by reused skill)
- Employee's contact name and email address (handled by reused skill)
- `cohort_training`, `support_requested`, `normally_remote`, `company_equipment`, `cross_city_move` attributes

## Workflow
1. [reuse skill: always-required-sections | when: position/start date/contact info needed | provides: Position & Start Date (Section A), Contact Info (Section B)]
2. If `cohort_training` is true, include Section C (Training Details)
3. If `support_requested` is true, include Section E (Relocation Support)
4. If `normally_remote` is true, include Section F (Access Slot)

## Verification
Confirm:
- Sections A and B are present via reuse
- Conditional sections (C/E/F) appear exactly when their attributes are true
- No duplicate sections
- All fields match reference data

## Constraints / Guardrails
- Only includes sections explicitly defined in this skill's rules
- Delegates foundational sections to a dedicated skill
- Does not handle sections D or G due to insufficient evidence for their inclusion criteria

## Output
An onboarding letter containing mandatory sections A/B and conditionally included sections C/E/F based on employee attributes
