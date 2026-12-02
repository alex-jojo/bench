---
name: od-od01-h03
description: |
  Evaluates promotions for orders with all six facts true by reusing CNY 20 off condition-check logic, then checking for Double points or Free shipping based on condition order.
---

# Promotion Evaluation for All-Fact Orders

## Purpose
Determines the correct promotion for orders meeting all six facts (a, b, c, d, e, f) by reusing CNY 20 off condition-check logic, then checking for Double points or Free shipping based on condition order.

## When to Use
- When evaluating promotions for orders with all six facts (a, b, c, d, e, f) true.
- When the first true condition among (e, d, f) determines "CNY 20 off", or other conditions determine "Double points" or "Free shipping".

## Inputs / Expected Context
- Order facts: `a`, `b`, `c`, `d`, `e`, `f`.
- Condition evaluation order: `e`, `d`, `f`, then `a AND c`, then `f AND b`.

## Workflow
1. [reuse skill: cny-20-off-promotion-condition-check | when: e, d, f | provides: CNY 20 off promotion check]
2. If "CNY 20 off" is applied, finalize the promotion.
3. If no promotion from step 1, check if `(a AND c)` is true. If yes, apply "Double points".
4. If no promotion from step 3, check if `(f AND b)` is true. If yes, apply "Free shipping".
5. If all checks fail, default to "No promotion".

## Verification
- Confirm "CNY 20 off" is applied when any of e, d, f are true and evaluated first.
- Ensure "Double points" is selected when (a AND c) is true and earlier than other conditions.
- Verify "Free shipping" is chosen when (f AND b) is true and earlier than other conditions.
- Confirm "No promotion" if all conditions fail.

## Constraints / Guardrails
- Prioritizes CNY 20 off conditions over other promotions.
- Assumes condition order follows `e`, `d`, `f`, then `a AND c`, then `f AND b`.
- Does not handle combinations outside these specific conditions.
- Relies on cny-20-off-promotion-condition-check for core eligibility logic.

## Output
- "CNY 20 off" if any condition (e, d, f) is true and evaluated first.
- "Double points" if (a AND c) is true and earlier than other conditions.
- "Free shipping" if (f AND b) is true and earlier than other conditions.
- "No promotion" if all conditions fail.
