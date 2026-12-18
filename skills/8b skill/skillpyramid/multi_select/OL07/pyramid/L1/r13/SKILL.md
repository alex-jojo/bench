---
name: onboarding-section-selection-with-appointment
description: |
  Selects onboarding sections based on employee attributes with mandatory appointment via appointment-required skill
---

# Onboarding Section Selection with Appointment

## Purpose
Determines required onboarding sections based on employee attributes while delegating appointment requirements to a specialized skill.

## When to Use
When selecting onboarding sections for employees with defined attributes (cohort training, relocation support, remote work status).

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `support_requested`, `normally_remote`, `company_equipment`

## Workflow
[reuse skill: appointment-required | when: onboarding | provides: Appointment]
1. If `cohort_training = true`, add section **d** ("Equipment handover")
2. If `support_requested = true`, add section **e** ("Relocation support")
3. If `normally_remote = true`, add section **f** ("Remote access")

## Verification
Confirm section "a" is added via reuse, and sections **d**, **e**, and **f** are included based on attribute values.

## Constraints / Guardrails
- Always requires appointment section via reuse
- Equipment handover (**d**) is mandatory for cohort training
- Relocation support (**e**) and remote access (**f**) depend on explicit attribute values

## Output
Onboarding draft with mandatory appointment section and conditional sections **d**, **e**, and **f** based on employee attributes
