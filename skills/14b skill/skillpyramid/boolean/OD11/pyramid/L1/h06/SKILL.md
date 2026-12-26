---
name: OD-od11-h06
description: |
  **Skill Induction for Instance H06 with Reused Condition Evaluation**
---

# Skill Induction for Instance H06

## Purpose
Determine the correct promotion label for an order that includes a store-brand item, is placed on a weekend, and has a subtotal ≥ 200 CNY using shared promotion evaluation logic.

## When to Use
When evaluating an order with facts d (subtotal ≥ 200 CNY), e (store-brand item), and f (weekend placement) to confirm that "Free shipping" is the correct promotion label.

## Inputs / Expected Context
- Boolean facts: d (true), e (true), f (true)
- Predefined condition order where d AND e AND f is evaluated first
- Promotion labels mapped to conditions (e.g., "Free shipping" for d AND e AND f)

## Workflow
1. [reuse skill: promotion-condition-evaluation | when: d AND e AND f | provides: promotion label]
2. Confirm the returned promotion label matches "Free shipping" for this scenario.

## Verification
Ensure the promotion label is "Free shipping" when d, e, and f are all true, and no lower-priority conditions (e.g., b AND c or d alone) override it.

## Constraints / Guardrails
- Conditions must be evaluated in the predefined order (d AND e AND f first).
- The shared promotion evaluation logic must not include promotion labels directly.

## Output
The promotion label "Free shipping" when d, e, and f are all true.
