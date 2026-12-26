---
name: multi-select-ol08-r13
description: |
  Provisional Skill: Section Inclusion Based on Attributes with Shared Foundations
---

# Provisional Skill: Section Inclusion Based on Attributes with Shared Foundations

## Purpose
Determines which sections to include in onboarding letters based on employee attributes, delegating foundational sections to a shared skill.

## When to Use
When provisioning onboarding letters with conditional sections, leveraging shared mandatory sections for all employees.

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- cohort_training status
- cross_city_move status
- support_requested status
- company_equipment status
- normally_remote status

## Workflow
[reuse skill: always-required-sections | when: foundational sections needed | provides: position/start date and contact details]
1. If `cohort_training` is true, write section "c" with training_session and training_date fields
2. If `cross_city_move` or `support_requested` is true, write section "e" with relocation_contact and relocation_deadline fields
3. If `company_equipment` is true, write section "d" with handover_method and handover_date fields
4. If `normally_remote` is true, write section "f" with remote_work_setup and remote_access fields

## Verification
Confirm all conditional sections are present with correct field values, and foundational sections are delegated properly.

## Constraints / Guardrails
- Always-required sections must be delegated exactly once
- Conditional sections must align with attribute values
- No duplicate sections allowed
- Field values must match reference data

## Output
Onboarding letter with mandatory foundational sections and conditional sections based on employee attributes
