---
name: multi-select-ol12-r03
description: |
  Onboarding Section Selection with Appointment Delegation
---

# Onboarding Section Selection with Appointment Delegation

## Purpose
Selects required onboarding sections based on employee attributes while ensuring mandatory appointment inclusion through skill reuse.

## When to Use
- When processing an onboarding work order with defined employee attributes
- When policy requires standardized appointment inclusion as a foundational step

## Inputs / Expected Context
- Employee attributes: cohort_training, company_equipment, support_requested, normally_remote
- Onboarding workflow initiation

## Workflow
[reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]
- Automatically adds section 'a' (Appointment) to the draft
- Evaluates conditional sections based on employee attributes:
  - Adds 'e' (Relocation support) if support_requested is true
  - Adds 'c' (Training schedule) if cohort_training is true
  - Adds 'd' (Equipment handover) if company_equipment is true
  - Leaves 'f' (Remote access) unresolved due to policy ambiguity
  - Excludes 'x' (Referral award) and 'y' (Anniversary benefit) as irrelevant

## Verification
- Confirm section 'a' is present via reuse reference
- Validate conditional sections (e, c, d) align with policy rules
- Ensure 'x' and 'y' are excluded as per evidence

## Constraints / Guardrails
- 'a' (Appointment) must be included before evaluating conditional sections
- 'f' (Remote access) remains unresolved due to policy ambiguity
- 'x' and 'y' are never required based on given facts

## Output
- Mandatory 'a' (Appointment) section added
- Conditional sections (e, c, d) added based on employee attributes
