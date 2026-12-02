---
name: multi-select-ol09-r20
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Reuse
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules

## Purpose
Provides conditional section inclusion rules for onboarding letters while delegating foundational sections to a reusable skill.

## When to Use
- When generating an onboarding letter with conditional sections (access slot, relocation support, training, equipment).
- After ensuring foundational sections (position/start date, contact info) are handled by the reusable skill.

## Inputs / Expected Context
- Employee attributes: `normally_remote`, `support_requested`, `cohort_training`, `company_equipment`.
- Reference data for section fields (e.g., `training_session`, `relocation_contact`).

## Workflow
[reuse skill: always-required-sections-a-b | when: foundational data is available | provides: position/start_date and contact_name/email]
1. If `normally_remote` is true, write section f (access slot) with correct date from reference data.
2. If `support_requested` is true, write section c (relocation support) with contact details from reference.
3. If `cohort_training` is true, write section d (training) with session details from reference.
4. If `company_equipment` is true, write section e (equipment) with asset list from reference.

## Verification
- Confirm foundational sections are delegated via reuse reference.
- Validate conditional sections appear exactly once with correct field values.
- Ensure no duplicate sections or missing mandatory components.

## Constraints / Guardrails
- Reuse reference must be the first step in workflow.
- Conditional sections require exact attribute matches.
- Field values must align with reference data to avoid errors.

## Output
- A completed onboarding letter with mandatory sections delegated and conditional sections included based on employee attributes.
