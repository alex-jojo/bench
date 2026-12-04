---
name: OD-od09-h15
description: |
  **Provisional Skill for Instance H15**
---

# Provisional Skill for Instance H15

## Purpose
Determine the correct promotion for an order with specific contextual facts using a standardized evaluation hierarchy.

## When to Use
When processing an order with the following characteristics: first order (a=1), app-placed (c=1), store-brand item present (e=1), subtotal < CNY 200 (d=0), non-member (b=0), and placed on Wednesday (f=0).

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)
- Historical submission showing "Free shipping" was incorrectly applied

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: promotion selection | provides: condition-based promotion evaluation]
2. Interpret the result of the evaluation to confirm the correct promotion label

## Verification
Confirm the evaluation follows the exact priority sequence: a AND b > d AND e > f AND c > default. For this case, verify that "Free shipping" is excluded due to d=0 and b=0, and "Double points" is not triggered due to b=0.

## Constraints / Guardrails
- Evaluation must strictly follow the priority sequence defined in evaluate-promotion-conditions
- Cannot override the shared logic for promotion selection
- Must account for historical feedback showing "Free shipping" was incorrectly applied in this context

## Output
The correct promotion label ("No promotion" in this case) based on the standardized evaluation hierarchy
