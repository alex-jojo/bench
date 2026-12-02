---
name: multi-select-ol06-r07
description: |
  Defines conditional section inclusion rules for onboarding letters while reusing core employee details from a shared skill
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules

## Purpose
Applies conditional logic to include optional sections in onboarding letters while reusing core employee information from a shared skill.

## When to Use
When preparing an onboarding letter with conditional sections based on employee attributes, after including foundational information from the core employee details skill.

## Inputs / Expected Context
- Employee attributes: `cross_city_move`, `support_requested`, `company_equipment`, `cohort_training`, `normally_remote`
- Employee's position, start date, contact name, and email (provided by the core-employee-details skill)

## Workflow
1. [reuse skill: core-employee-details | when: letter preparation | provides: position, start_date, contact_name, contact_email]
2. If `cross_city_move: true` **and** `support_requested: true`, include section **e** (relocation_contact, relocation_deadline)
3. If `company_equipment: true`, include section **d** (handover_method, handover_date)
4. If `cohort_training: true` **or** `normally_remote: false`, include section **c** (training_details)
5. Ensure no duplicate sections in the draft

## Verification
Confirm:
- Core sections are included via reuse
- Conditional sections match attribute values
- No duplicate entries in the draft

## Constraints / Guardrails
- Cannot omit core sections
- Conditional sections must align with attribute values
- Must not include sections without proper triggers

## Output
An onboarding letter containing core employee information and conditionally included sections based on employee attributes
