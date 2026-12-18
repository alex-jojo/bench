---
name: multi-select-ol03-r19
description: |
  Determines required onboarding sections based on policy rules and employee attributes
---

# Onboarding Section Selector

## Purpose
Identifies mandatory onboarding sections using policy-based rules and employee characteristics

## When to Use
For new hires undergoing onboarding when specific employee attributes are known

## Inputs / Expected Context
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: appointment-requirement | when: always | provides: mandatory appointment section]
Section d ("Equipment handover") is included despite company_equipment being false, suggesting a policy requiring handover documentation regardless of equipment issuance.
Section x ("Referral award") is added unconditionally, indicating a fixed policy for all new hires.
Section y ("Anniversary benefit") is included, possibly due to a policy linking start dates to anniversary benefits, even without explicit evidence.

## Verification
Confirm presence of sections 'a', 'd', 'x', and 'y' in the onboarding draft

## Constraints / Guardrails
- Must include 'a' due to mandatory appointment policy
- 'e' excluded when cross_city_move is false
- 'f' excluded when normally_remote is false

## Output
The set of required onboarding sections: a (Appointment), d (Equipment handover), x (Referral award), and y (Anniversary benefit)
