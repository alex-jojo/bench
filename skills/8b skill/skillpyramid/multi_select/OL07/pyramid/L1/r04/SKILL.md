---
name: onboarding-section-selection-with-appointment-delegation
description: |
  Selects required onboarding sections while delegating appointment management to a specialized skill.
---

# Onboarding Section Selection with Appointment Delegation

## Purpose
Selects required onboarding sections while delegating appointment management to a specialized skill.

## When to Use
When determining required onboarding sections for new hires, with mandatory appointment handling via reuse.

## Inputs / Expected Context
- New hire onboarding request
- Employee attributes (cohort_training, support_requested, normally_remote, etc.)

## Workflow
[reuse skill: appointment-required | when: onboarding initiated | provides: mandatory appointment]
1. Add section "b" (Onboarding contact) as always required
2. If support_requested = true, add section "e" (Relocation support)
3. If normally_remote = true, add section "f" (Remote access)

## Verification
Confirm section "a" is added via appointment-required, and other sections are added based on conditions.

## Constraints / Guardrails
- Must delegate appointment management to specialized skill
- Other sections follow explicit fact-based rules
- No exceptions for mandatory appointment

## Output
Onboarding draft with mandatory appointment and conditionally added sections
