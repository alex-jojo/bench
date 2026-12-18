---
name: multi-select-ol12-r06
description: |
  Onboarding Section Selection Based on Employee Attributes with mandatory Appointment
---

# Onboarding Section Selection Based on Employee Attributes

## Purpose
Selects required onboarding sections based on employee attributes while ensuring mandatory appointment inclusion.

## When to Use
- When processing new employee onboarding workflows
- When policy requires mandatory appointment as foundational requirement

## Inputs / Expected Context
- Employee attributes: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
- Onboarding workflow initiation

## Workflow
[reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]
- Automatically adds section 'a' (Appointment) to the onboarding draft
- [reuse skill: multi-select-ol12-r06 | when: section 'b' required | provides: Onboarding contact]
- Adds section 'b' (Onboarding contact) as always required
- Evaluates company_equipment to determine section 'd' (Equipment handover) requirement
- Checks normally_remote status for potential section 'f' (Remote access) inclusion
- Excludes section 'e' (Relocation support) when support_requested and cross_city_move are both false
- Maintains 'x' (Referral award) and 'y' (Anniversary benefit) as untested possibilities

## Verification
- Confirm section 'a' is present in the draft
- Validate section 'b' is always included
- Verify conditional sections 'd', 'f', and 'e' follow their respective rules
- Ensure no policy exceptions override mandatory requirements

## Constraints / Guardrails
- Cannot exclude section 'a' under any policy
- Section 'b' must always be included
- Conditional sections depend on specified employee attributes
- 'x' and 'y' remain untested possibilities
- Must reuse always-appointment before evaluating conditional sections

## Output
- Onboarding draft with mandatory section 'a' (Appointment)
- Required sections 'b' (Onboarding contact)
- Conditional sections 'd' (Equipment handover) when company_equipment is true
- Potential sections 'f' (Remote access) when normally_remote is true
- Excluded sections 'e' (Relocation support) when support_requested and cross_city_move are both false
