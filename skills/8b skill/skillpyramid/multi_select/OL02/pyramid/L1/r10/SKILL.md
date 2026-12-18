---
name: multi-select-ol02-r10
description: |
  Onboarding Section Selection Based on Employee Attributes with Reuse
---

# Provisional Skill: Onboarding Section Selection Based on Employee Attributes

## Purpose
Selects required onboarding sections based on employee attributes using atomic capabilities for appointments and remote access.

## When to Use
- When determining mandatory sections for new hires
- When evaluating conditional requirements for "a" (Appointment) and "f" (Remote Access)

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `normally_remote` (boolean)
- `support_requested` (boolean)
- `company_equipment` (boolean)
- `cohort_training` (boolean)

## Workflow
1. [reuse skill: appointment-remote-access | when: cross_city_move or normally_remote | provides: a and f]
2. Add "b" (Onboarding contact) as mandatory for all workflows
3. Evaluate other sections based on remaining attributes:
   - Include "x" (Referral award) if referral incentives apply
   - Include "y" (Anniversary benefit) as standard onboarding perk
   - Exclude "c", "d", "e" unless specific conditions are met

## Verification
Confirm "a" and/or "f" are present based on attribute values
Verify "b" is always included
Ensure other sections follow documented policies

## Constraints / Guardrails
- Only handles "a" and "f" through atomic skill reuse
- "b" is always required regardless of attributes
- Other sections depend on separate policy rules
- Must be used with complementary section evaluation skills

## Output
Set containing "a", "b", and/or "f" with potential additional sections based on attributes
