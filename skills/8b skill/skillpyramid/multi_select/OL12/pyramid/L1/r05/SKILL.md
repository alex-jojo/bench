---
name: multi-select-ol12-r05
description: |
  Onboarding letter section inclusion rules with delegated mandatory sections
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, delegating mandatory sections to a reusable skill.

## When to Use
When generating an onboarding letter for an employee with specific attributes affecting section requirements.

## Inputs / Expected Context
- Employee's position and start date (handled by always-required-sections)
- Employee's contact name and email address (handled by always-required-sections)
- Employee's normally_remote status
- Employee's cross_city_move status
- Employee's support_requested status

## Workflow
1. [reuse skill: always-required-sections | when: onboarding letter generated | provides: position & start date, contact info]
2. If employee is normally_remote: Include section "f" (Access Slot)
3. If employee requires relocation support: Include relocation sections (handover method, relocation contact)
4. Exclude section "y" (Benefit Name) as it was incorrectly included in previous attempts

## Verification
Confirm mandatory sections are included via reuse, conditional sections are added based on attributes, and excluded sections are omitted.

## Constraints / Guardrails
- Must delegate mandatory sections to always-required-sections
- Conditional sections depend on specific attribute values
- Cannot include excluded sections like "y" (Benefit Name)

## Output
Onboarding letter with mandatory sections from always-required-sections and attribute-dependent sections as applicable
