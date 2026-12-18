---
name: multi-select-ol01-r01
description: |
  Determines required onboarding sections based on employee attributes and policy dependencies
---

# Multi-Select Onboarding Sections

## Purpose
Identifies and selects required onboarding sections for a work order based on employee characteristics and organizational policies.

## When to Use
When configuring an onboarding work order and determining which sections (a-f) are mandatory based on employee attributes.

## Inputs / Expected Context
- Employee attributes: cohort_training, cross_city_move, normally_remote, support_requested, company_equipment
- Work order requiring onboarding sections

## Workflow
1. Confirm "a (Appointment)" is required (always mandatory)
2. [reuse skill: appointment-scheduling | when: "a (Appointment)" is required | provides: "Mandatory onboarding appointment scheduling"]
3. Evaluate "c (Training schedule)" if cohort_training is false
4. Include "e (Relocation support)" when cross_city_move is false despite support_requested being false
5. Add "f (Remote access)" if normally_remote is true
6. Exclude "d (Equipment handover)" when company_equipment is true but employee is remote

## Verification
- Check work order draft contains sections a, c, e, and f
- Confirm appointment scheduling is delegated to the shared skill
- Validate exclusion of non-applicable sections like d, x, and y

## Constraints / Guardrails
- Must always include section "a"
- Cannot skip appointment scheduling even if other sections are excluded
- Requires complete employee attribute data for accurate selection

## Output
- Complete work order draft with required sections
- Delegated appointment scheduling to shared skill
- Excluded non-applicable sections based on policy
