---
name: multi-select-ol07-r10
description: |
  Provisional Skill: Onboarding Section Selection Rules with Appointment Delegation
---

# Provisional Skill: Onboarding Section Selection Rules

## Purpose
Determines required onboarding sections based on employee attributes, delegating appointment requirements to a specialized skill.

## When to Use
When selecting onboarding sections for new hires with various attributes.

## Inputs / Expected Context
- Employee attributes: cohort_training, company_equipment, support_requested, normally_remote
- Onboarding workflow configuration

## Workflow
[reuse skill: appointment-required | when: always required for onboarding | provides: mandatory appointment]
1. If `cohort_training` is true, add section "c" (Training schedule)
2. If `company_equipment` is true, add section "d" (Equipment handover)
3. If `support_requested` is true, add section "e" (Relocation support)
4. Verify all required sections are included in the draft

## Verification
Confirm section "a" (Appointment) is present via the reused skill, and other sections are added based on attribute values.

## Constraints / Guardrails
- Appointment (a) is non-negotiable per policy
- Other sections depend on specific attribute values
- No direct mention of sections f, x, or y in workflow

## Output
Onboarding draft containing required sections with mandatory appointment confirmed
