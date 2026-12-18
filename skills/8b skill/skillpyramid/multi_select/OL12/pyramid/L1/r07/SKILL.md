---
name: multi-select-ol12-r07
description: |
  Ensures mandatory Appointment (a) inclusion via reuse of always-appointment skill, then evaluates conditional sections based on employee attributes
---

# Multi-Select OL12 R07

## Purpose
Guarantees mandatory Appointment section inclusion through skill reuse, then evaluates conditional sections based on employee attributes

## When to Use
- When processing onboarding work orders requiring mandatory appointment
- When evaluating conditional sections based on employee attributes

## Inputs / Expected Context
- Employee attributes: support_requested, cross_city_move, company_equipment, cohort_training, normally_remote
- Onboarding workflow initiation

## Workflow
[reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]
- Automatically adds section 'a' (Appointment) to the onboarding draft
- Evaluates conditional sections based on employee attributes:
  - Add section 'e' (Relocation support) if support_requested is true
  - Add section 'd' (Equipment handover) if company_equipment is true
  - Add section 'c' (Training schedule) if cohort_training is true
  - Add section 'b' (Onboarding contact) if implicit in welcome letter task
  - Exclude sections 'f' (Remote access) and 'y' (Anniversary benefit) due to lack of supporting facts

## Verification
- Confirm section 'a' is present in the draft
- Validate conditional sections match employee attributes
- Ensure no policy exceptions override mandatory requirements

## Constraints / Guardrails
- Cannot remove mandatory appointment section
- Conditional sections must align with explicit policy rules
- Must reuse always-appointment before evaluating conditional sections

## Output
- Onboarding draft containing mandatory Appointment section and conditionally required sections based on employee attributes
