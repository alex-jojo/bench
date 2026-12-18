---
name: multi-select-ol07-r02
description: |
  Onboarding section selection rules with mandatory appointment delegation
---

# Onboarding Section Selection Rules

## Purpose
Determines required onboarding sections based on employee attributes and workflow needs.

## When to Use
When selecting sections for new employee onboarding workflows.

## Inputs / Expected Context
- Employee attributes: cohort_training, support_requested, company_equipment, normally_remote, cross_city_move
- Onboarding workflow requirements

## Workflow
[reuse skill: appointment-required | when: mandatory appointment | provides: section "a"]
1. Check if relocation support (e) is required when support_requested = true
2. Add equipment handover (d) when company_equipment = true
3. Include remote access (f) when normally_remote = true
4. Handle unresolved cases: referral award (x) and anniversary benefit (y) may be added based on unobserved rules
5. Training schedule (c) may be omitted if cohort_training = true but not required per policy

## Verification
Confirm section "a" is added through appointment-required skill and other sections are included based on attribute conditions.

## Constraints / Guardrails
- Appointment (a) is mandatory in all cases
- Other sections depend on specific attribute values
- Unresolved cases (x, y, c) may require additional policy clarification

## Output
Onboarding draft with required sections: a (via appointment-required), e/d/f based on attributes, and potential inclusion of x/y with unknown triggers
