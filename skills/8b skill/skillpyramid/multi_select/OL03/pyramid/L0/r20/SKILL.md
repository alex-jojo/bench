---
name: multi-select-ol03-r20
description: |
  Manages onboarding section selection with conditional requirements
---

# Onboarding Section Selection

## Purpose
Determines which onboarding sections are required based on employee attributes

## When to Use
When configuring onboarding work orders with employee-specific parameters

## Inputs / Expected Context
- cohort_training: boolean
- company_equipment: boolean
- cross_city_move: boolean
- support_requested: boolean
- normally_remote: boolean

## Workflow
[reuse skill: appointment-requirement | when: always | provides: mandatory appointment section]
If company_equipment is true, add section "d" (Equipment handover)
If support_requested is true, add section "e" (Relocation support)
If normally_remote is true, add section "f" (Remote access)

## Verification
Confirm presence of section 'a' from appointment-requirement and conditionally add 'd', 'e', or 'f' based on input parameters

## Constraints / Guardrails
- Must include appointment section through reuse
- Cannot add sections outside defined conditions
- Cannot include 'x' (Referral award) under any circumstances

## Output
Onboarding draft with mandatory appointment section and conditionally added equipment/relocation sections
