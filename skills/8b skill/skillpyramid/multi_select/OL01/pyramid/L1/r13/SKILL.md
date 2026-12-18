---
name: multi-select-ol01-r13
description: |
  Onboarding section selection with mandatory appointment scheduling
---

# Onboarding Section Selection

## Purpose
Determines required onboarding sections based on employee attributes while delegating appointment scheduling to a dedicated skill.

## When to Use
When selecting onboarding sections for new employees, always include appointment scheduling (a) as a foundational requirement.

## Inputs / Expected Context
- Employee attributes: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
- Onboarding workflow parameters

## Workflow
[reuse skill: appointment-scheduling | when: always | provides: appointment scheduling]
1. Verify mandatory section "a" (Appointment) is included through delegated scheduling
2. When cohort_training is true, add section "c" (Training schedule)
3. When company_equipment is true, add section "d" (Equipment handover)
4. For non-remote employees (normally_remote false), skip section "f" (Remote access)
5. Only add optional sections "x" (Referral award) and "y" (Anniversary benefit) if explicitly requested

## Verification
Confirm appointment scheduling is completed and required sections are present based on employee attributes.

## Constraints / Guardrails
- Appointment scheduling (a) is always required
- Other sections depend on specific policy conditions
- Cannot add sections beyond those explicitly mandated by facts

## Output
Curated list of required onboarding sections with confirmed appointment scheduling
