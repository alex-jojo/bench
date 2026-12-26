---
name: od-od02-h09
description: |
  Applies "Double points" promotion when app channel (c) and subtotal ≥ CNY 200 (d) are both true, using condition evaluation order from shared skill
---

# Double Points Promotion

## Purpose
Applies "Double points" promotion when an order meets specific conditions related to app usage and subtotal.

## When to Use
When evaluating promotions for orders placed through the app with a subtotal of at least CNY 200.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
[reuse skill: condition-evaluation-order | when: conditions are checked in order d > e > f > a > b > c | provides: condition prioritization]

1. Evaluate conditions in order d > e > f > a > b > c using shared skill
2. If the first true condition is d (subtotal ≥ CNY 200) and condition c (app channel) is also true, apply "Double points"
3. If no conditions are met, apply "No promotion" default

## Verification
Confirm conditions are evaluated in order d > e > f > a > b > c. Validate that "Double points" is applied only when both d and c are true.

## Constraints / Guardrails
- Must strictly follow condition evaluation order from shared skill
- Requires all six facts to be available for complete evaluation
- Does not handle promotions outside of "Double points" logic
