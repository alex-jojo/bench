---
name: onboarding-section-selection-based-on-facts
description: |
  Determines required onboarding sections based on employee attributes and policy rules
---

# Onboarding Section Selection Based on Facts

## Purpose
Selects required onboarding sections using fact-driven rules for new hires.

## When to Use
When provisioning onboarding sections for employees with known attributes.

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
1. Always include sections a (Appointment) and b (Onboarding contact)
2. Add section c (Training schedule) if cohort_training is true
3. Add section d (Equipment handover) if company_equipment is true OR cross_city_move is true
4. Add section e (Relocation support) if support_requested is true OR cross_city_move is true
5. Add section f (Remote access) if normally_remote is true
6. Always include section x (Referral award)

## Verification
Confirm all sections match the specified conditions in the employee's attributes.

## Constraints / Guardrails
- Only add sections explicitly tied to the provided facts
- Do not include sections x or y without clear policy justification
- Follow the exact conditions from the merged policy rules

## Output
Set of required section IDs (a, b, c, d, e, f, x) based on employee attributes
