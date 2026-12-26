---
name: multi-select-ol06-r03
description: |
  Provisional Skill for Equipment, Remote Access, and Mandatory Benefits
---

# Provisional Skill for Equipment, Remote Access, and Mandatory Benefits

## Purpose
Handle equipment handover, remote access, and mandatory benefits for onboarding workflows while reusing universal appointment requirement.

## When to Use
When onboarding an employee with specific equipment, remote work, or benefit requirements, while ensuring mandatory appointment inclusion via reuse.

## Inputs / Expected Context
- Employee facts: company_equipment, normally_remote, support_requested, cross_city_move, cohort_training
- Policy requirements for mandatory sections (x, y)

## Workflow
1. [reuse skill: universal-appointment-requirement | when: onboarding starts | provides: mandatory appointment inclusion]
2. Add section "d" (Equipment handover) if `company_equipment` is true
3. Add section "f" (Remote access) if `normally_remote` is true
4. Always include sections "x" (Referral award) and "y" (Anniversary benefit)
5. Do not add sections "e" (Relocation support) or "c" (Training schedule) under current conditions

## Verification
- Confirm "a" (Appointment) is included via reuse reference
- Verify "d" and "f" are conditionally added based on employee facts
- Ensure "x" and "y" are always present
- Confirm "e" and "c" are excluded per policy

## Constraints / Guardrails
- Do not add "e" (Relocation support) without explicit policy requirement
- Do not add "c" (Training schedule) for cohort training without additional conditions
- Always follow universal-appointment-requirement policy

## Output
Onboarding draft containing:
- Mandatory "a" (Appointment) via reuse
- Conditional "d" and "f"
- Mandatory "x" and "y"
- Excluded "e" and "c" under current conditions
