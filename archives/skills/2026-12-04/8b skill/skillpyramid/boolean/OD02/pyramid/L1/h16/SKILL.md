---
name: od-od02-h16
description: |
  Applies "Double points" promotion when first order condition is met after evaluating higher-priority conditions
---

# Double Points Promotion

## Purpose
Applies "Double points" promotion when a customer's first order meets the condition after evaluating higher-priority promotions.

## When to Use
When determining promotions for a customer's first order, after checking higher-priority conditions like subtotal, store-brand items, or weekend orders.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
1. [reuse skill: condition-evaluation-order | when: evaluating promotion eligibility | provides: condition priority check]
2. If the first true condition is a (first order), apply "Double points"
3. If all conditions are false, apply "No promotion" default

## Verification
Confirm that "Double points" is only applied when a is the first true condition in the evaluation order. Validate that higher-priority conditions (d, e, f) are checked before a.

## Constraints / Guardrails
- Must rely on condition-evaluation-order for priority checking
- Cannot override condition evaluation order
- Requires all six facts for complete evaluation
- Only applies "Double points" when a is the first true condition
