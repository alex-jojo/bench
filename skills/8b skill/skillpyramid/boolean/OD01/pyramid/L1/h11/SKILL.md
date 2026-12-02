---
name: od-od01-h11
description: |
  Applies "CNY 20 off" promotion when order is a first order via app and meets CNY 20 off conditions.
---

## Purpose
Determines promotion for first orders placed via app by delegating to CNY 20 off promotion logic.

## When to Use
- When evaluating promotions for first orders (a) placed via app (c).
- When the promotion depends on store-brand items, subtotal ≥ CNY 200, or weekend orders.

## Inputs / Expected Context
- Order facts: `a` (first order), `c` (placed via app).
- Reuse cny-20-off-promotion-condition-check for evaluating e, d, f conditions.

## Workflow
1. Check if `a` (first order) and `c` (placed via app) are true.
2. [reuse skill: cny-20-off-promotion-condition-check | when: a and c are true | provides: CNY 20 off promotion check]
3. Return the result from the CNY 20 off promotion evaluation.

## Verification
- Confirm "CNY 20 off" is applied when a and c are true and any of e, d, or f is true in order.
- Ensure "No promotion" is selected if a or c is false, or all CNY 20 off conditions are false.

## Constraints / Guardrails
- Requires both a and c to be true to trigger CNY 20 off evaluation.
- Does not handle other promotions or conditions outside of CNY 20 off.
- Depends on cny-20-off-promotion-condition-check for condition evaluation logic.

## Output
- "CNY 20 off" if a and c are true and any of e, d, or f is true in order.
- "No promotion" if a or c is false, or all CNY 20 off conditions are false.
