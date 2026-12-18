---
name: multi-select-ol12-r15
description: |
  Onboarding Section Selection Based on Relocation and Training Needs with Mandatory Appointment
---

# Onboarding Section Selection Based on Relocation and Training Needs

## Purpose
Selects required onboarding sections based on employee attributes while ensuring mandatory appointment inclusion through delegated reuse.

## When to Use
- When evaluating onboarding section requirements
- After initiating the onboarding workflow (reuse always-appointment first)

## Inputs / Expected Context
- Employee attributes: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
- Onboarding workflow initiation signal

## Workflow
[reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]
- Automatically adds section 'a' (Appointment) to the draft
- Evaluates equipment handover (d) requirements independently
- Checks relocation support (x) conditions separately

## Verification
- Confirm section 'a' is present in the draft
- Validate equipment handover (d) logic is applied correctly
- Ensure referral award (x) is included when support_requested = true

## Constraints / Guardrails
- Cannot override mandatory appointment requirement
- Equipment handover (d) must be included even if company_equipment = false
- Relocation support (x) depends on support_requested = true

## Output
- Sections 'a' (Appointment), 'd' (Equipment handover), and 'x' (Referral award) added based on conditions
