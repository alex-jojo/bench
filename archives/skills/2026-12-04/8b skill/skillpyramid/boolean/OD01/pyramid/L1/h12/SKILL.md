---
name: od-od01-h12
description: |
  Determines the "Free shipping" promotion by checking if the order was placed on a Saturday or Sunday (fact f) and delegates to the canonical "CNY 20 off" promotion logic for shared condition evaluation.
---

# Weekend Promotion Check

## Purpose
Applies the "Free shipping" promotion when the order was placed on a Saturday or Sunday (fact f) and delegates to the canonical "CNY 20 off" promotion logic for shared condition evaluation.

## When to Use
- When evaluating promotions for orders placed on weekends (fact f).
- When the weekend check is the first condition in the evaluation sequence.

## Inputs / Expected Context
- Order facts: `f` (Saturday/Sunday).
- Condition evaluation order: `f` (priority) followed by other conditions.

## Workflow
1. [reuse skill: cny-20-off-promotion-condition-check | when: fact f is true and prioritized | provides: promotion outcome]
2. If the promotion is not determined by the reused skill, default to "No promotion".

## Verification
- Confirm "Free shipping" is applied when fact f is true and prioritized.
- Ensure "No promotion" is selected if the reused skill does not apply.

## Constraints / Guardrails
- Assumes the reused skill handles weekend conditions as part of its logic.
- Does not handle combinations outside the reused skill's scope.

## Output
- "Free shipping" if fact f is true and prioritized.
- "No promotion" if the reused skill does not apply.
