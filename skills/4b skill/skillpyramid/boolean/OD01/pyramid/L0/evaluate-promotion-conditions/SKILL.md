---
name: evaluate-promotion-conditions
description: |
  Evaluates conditions in sequence to determine the applicable promotion for an order.
---

# Evaluate Promotion Conditions

## Purpose
Determines the correct promotion by evaluating conditions in sequence and applying the first true condition.

## When to Use
- When assessing promotions based on order characteristics (first order, membership, app usage, subtotal, store-brand item, weekend placement).
- When the promotion logic depends on evaluating conditions in a specific priority order.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app usage), d (subtotal ≥ 200), e (store-brand item), f (weekend).
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion".

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: a (first order) | provides: check condition a] → apply "Double points".
2. If a is false, [reuse skill: evaluate-promotion-conditions | when: b (membership) AND c (app usage) | provides: check condition b/c] → apply "Double points".
3. If neither a nor b/c is true, [reuse skill: evaluate-promotion-conditions | when: d (subtotal ≥ 200) AND e (store-brand item) | provides: check condition d/e] → apply "Free shipping".
4. If none of the above, [reuse skill: evaluate-promotion-conditions | when: f (weekend) | provides: check condition f] → apply "CNY 20 off".
5. If all conditions are false, apply "No promotion".

## Verification
- Confirm the first true condition in the sequence matches the applied promotion.
- Validate that subsequent conditions are not evaluated once a promotion is applied.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b/c → d/e → f).
- "No promotion" is only applied if all conditions are false.
- Prioritizes the first true condition regardless of other potential matches.

## Output
- The promotion applied based on the first true condition in the sequence.
