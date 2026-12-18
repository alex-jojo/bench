---
name: multi-select-ol12-r20
description: |
  Ensures mandatory sections for onboarding workflows, delegating appointment requirement to reusable component
---

# Onboarding Section Requirements

## Purpose
Identifies mandatory and conditional sections for onboarding workflows, leveraging reusable components for consistent requirements.

## When to Use
- When determining required sections for new employee onboarding
- When evaluating conditional requirements based on employee attributes

## Inputs / Expected Context
- Employee attributes including cross_city_move, support_requested, cohort_training, company_equipment, and normally_remote
- Onboarding workflow context

## Workflow
[reuse skill: always-appointment | when: onboarding | provides: Appointment (a)]
1. Evaluate conditional requirements based on employee attributes:
   - If cohort_training = true → include Training schedule (c)
   - If company_equipment = true → include Equipment handover (d)
   - If support_requested = true and cross_city_move = true → include Relocation support (e)
   - If normally_remote = true → include Remote access (f)
2. Flag unresolved sections requiring policy clarification

## Verification
- Confirm Appointment (a) is included via reuse
- Validate conditional sections against attribute values
- Identify unresolved sections for further review

## Constraints / Guardrails
- Cannot override mandatory sections (a)
- Conditional requirements must align with documented policies
- Unresolved sections must be flagged for policy review

## Output
- Onboarding sections including Appointment (a) and conditionally required sections
- Identification of unresolved requirements needing policy clarification
