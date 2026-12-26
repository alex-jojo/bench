---
name: multi-select-ol01-r05
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Mandatory Sections Delegation
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in onboarding letters based on employee attributes, delegating always-required sections to a shared skill.

## When to Use
- When generating an onboarding letter with conditional section inclusion
- After ensuring mandatory sections are handled by the shared skill

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`
- Reference data for conditional sections (e.g., "d", "y")

## Workflow
1. [reuse skill: position-start-date-contact-details | when: generating base letter | provides: position/start date and contact details]
2. If `support_requested` is true, include Section "d" (Handover Method & Date)
3. If `cross_city_move` is true and `support_requested` is true, include Section "y" (Benefit Name)
4. If `cohort_training` is true, include Section "c" (Training Details)
5. If `normally_remote` is true, include Section "f" (Remote Setup Guide)

## Verification
- Confirm mandatory sections "a" and "b" are included via reuse
- Validate conditional sections are added only when their attributes are true
- Ensure no duplicate sections are appended

## Constraints / Guardrails
- Cannot modify or omit mandatory sections "a" and "b"
- Conditional sections must follow exact attribute rules
- Reuse reference must be the first step in workflow

## Output
- Onboarding letter with mandatory sections delegated and conditional sections added based on employee attributes
