---
name: multi-select-ol03-r15
description: |
  Onboarding Section Selection for Cross-City Relocation with Support Requests
---

# Onboarding Section Selection for Cross-City Relocation with Support Requests

## Purpose
Select required onboarding sections when an employee is moving from another city and has requested relocation support, using the shared rule engine.

## When to Use
When both `cross_city_move = true` and `support_requested = true` in the onboarding work order.

## Inputs / Expected Context
- Employee facts: 
  - `cross_city_move` (boolean)
  - `support_requested` (boolean)

## Workflow
1. Confirm `cross_city_move = true` and `support_requested = true`
2. [reuse skill: section-selection-rule-engine | when: cross_city_move and support_requested | provides: required section mapping]
3. Add sections returned by the rule engine (includes "a", "e", "x", "y" based on policy)

## Verification
Ensure the rule engine returns sections "a", "e", "x", and "y" when both conditions are true, matching trajectory R15.

## Constraints / Guardrails
- Only apply when both relocation and support conditions are explicitly true
- Do not assume additional sections beyond what the rule engine returns
- Verify against policy note about section names not directly mapping to fact attributes

## Output
Array of required section IDs ["a", "e", "x", "y"] for this specific scenario
