---
name: multi-select-ol03-r04
description: |
  Selects onboarding sections for cross-city relocation with support request using rule engine
---

# Cross-City Relocation Section Selector

## Purpose
Determine required onboarding sections when an employee is moving from another city and has requested relocation support, using a policy-driven rule engine.

## When to Use
When processing onboarding work orders where `cross_city_move = true` and `support_requested = true`.

## Inputs / Expected Context
- Employee facts:
  - `cross_city_move = true`
  - `support_requested = true`
  - `company_equipment` (boolean)
  - `normally_remote` (boolean)
  - `cohort_training` (boolean)

## Workflow
1. Confirm `cross_city_move = true` and `support_requested = true` from the work order
2. [reuse skill: section-selection-rule-engine | when: policy-defined conditions | provides: required section mapping]
3. Add all sections returned by the rule engine to the onboarding draft

## Verification
Ensure the draft includes:
- Section **a** (Appointment) as required by policy
- Section **e** (Relocation support) due to `support_requested = true`
- Section **d** (Equipment handover) if `company_equipment = true`
- Section **c** (Training schedule) if `cohort_training = true`
- Section **f** (Remote access) if `normally_remote = true`

## Constraints / Guardrails
- Never assume sections based on names (e.g., "relocation" in section e)
- Only include sections explicitly required by the rule engine
- Always validate against the five defined employee facts

## Output
Array of required section IDs (e.g., ["a", "e", "d"]) determined by the rule engine
