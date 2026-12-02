---
name: od-od02-h20
description: |
  Applies "Double points" promotion when app channel (c) is the first true condition after evaluating d > e > f > a > b > c
---

# Promotion via App Channel

## Purpose
Applies "Double points" promotion when order is placed through the app (c), after evaluating higher-priority conditions.

## When to Use
When checking promotions and the app channel (c) is the first true condition after evaluating d > e > f > a > b > c.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
1. [reuse skill: condition-evaluation-order | when: checking promotion eligibility | provides: condition priority sequence]
2. If the first true condition is c (app channel):
   - Apply "Double points" promotion
3. Else:
   - Follow promotion logic from other skills

## Verification
Confirm "Double points" is only applied when c is the first true condition after evaluating d > e > f > a > b > c.

## Constraints / Guardrails
- Only applies "Double points" when c is the first true condition
- Requires all six facts to be available for complete evaluation
- Depends on condition-evaluation-order for priority sequence
- Cannot override condition evaluation order from condition-evaluation-order

## Output
[reuse skill: condition-evaluation-order | when: condition evaluation needed | provides: ordered condition checks]
