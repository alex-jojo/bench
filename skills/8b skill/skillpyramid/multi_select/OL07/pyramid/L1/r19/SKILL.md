---
name: onboarding-appointment-delegation
description: |
  Delegates mandatory appointment section "a" to appointment-required skill based on cross-city move conditions
---

# Onboarding Appointment Delegation

## Purpose
Triggers the mandatory appointment section "a" via appointment-required skill when cross-city move conditions are met.

## When to Use
When handling onboarding requests with cross_city_move = true and normally_remote = true.

## Inputs / Expected Context
- Employee attributes: cross_city_move, normally_remote, company_equipment
- Onboarding request for new employee

## Workflow
[reuse skill: appointment-required | when: cross_city_move = true | provides: mandatory appointment]
1. Verify cross_city_move and normally_remote conditions are true
2. Trigger appointment-required skill for mandatory appointment section "a"
3. Always add section "b" (Onboarding contact)
4. If company_equipment = true, add section "d" (Equipment handover)

## Verification
Confirm section "a" is added via appointment-required when cross_city_move = true. Verify sections "b" and "d" are added under their respective conditions.

## Constraints / Guardrails
- Must use appointment-required for mandatory appointment when cross_city_move = true
- Always include section "b" for onboarding contact
- Equipment handover ("d") depends on company_equipment attribute

## Output
Onboarding draft with mandatory appointment (a), onboarding contact (b), and equipment handover (d) when applicable
