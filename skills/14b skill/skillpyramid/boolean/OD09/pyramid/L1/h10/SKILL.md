---
name: od-od09-h10
description: |
  **Skill for Instance H10** using shared promotion evaluation logic
---

# Evaluate Promotion for Instance H10

## Purpose
Determine the correct promotion for this order using the shared priority-based condition evaluation.

## When to Use
When processing an order with known facts (a-f) and needing to apply the correct promotion based on the shared evaluation hierarchy.

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: promotion selection | provides: promotion evaluation hierarchy]
2. Apply the result of the shared evaluation to this order's specific context

## Verification
Confirm the promotion selection follows the shared priority sequence: a AND b > d AND e > f AND c > default.

## Constraints / Guardrails
- Must use the shared promotion evaluation logic
- Cannot override the priority sequence defined in the shared skill
- Must respect the shared default behavior when all conditions fail

## Output
The correct promotion label ("Double points", "Free shipping", "CNY 20 off", or "No promotion") determined via the shared evaluation
