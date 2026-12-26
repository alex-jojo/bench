---
name: OD-od12-h12
description: |
  Evaluates promotion eligibility using the shared "CNY 20 off" condition logic.
---

# Promotion Evaluation for Instance H12

## Purpose
Determine promotion eligibility by reusing the shared "CNY 20 off" condition evaluation logic.

## When to Use
When assessing promotions for an order where conditions b (membership), c (app), and d (subtotal ≥ CNY 200) are relevant.

## Inputs / Expected Context
- Membership status (`b`)
- Order placement method (`c`)
- Merchandise subtotal (`d`)

## Workflow
1. [reuse skill: condition-evaluation-cny20off | when: b, c, d | provides: promotion eligibility]
2. Return the promotion label from the shared evaluation logic.

## Verification
Confirm the promotion label matches the shared skill's output for the given conditions.

## Constraints / Guardrails
- Only evaluates conditions b, c, and d as defined in the shared skill.
- Does not handle store-brand items (`e`) or weekend orders (`f`).

## Output
Promotion label: "CNY 20 off" if any of the first three conditions are true; otherwise "No promotion".
