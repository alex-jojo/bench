---
name: od-od02-h18
description: |
  Determines promotion based on condition evaluation order using shared atomic capability
---

# Promotion Decision Based on Condition Order

## Purpose
Applies promotions by evaluating conditions in a fixed priority sequence to determine the correct promotion label.

## When to Use
When resolving promotions for orders that meet multiple conditions, prioritizing based on the shared evaluation order.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions d > e > f > a > b > c | provides: condition priority check]
2. Use the first true condition from the evaluation to determine promotion:
   - If d (subtotal ≥ CNY 200) is true → "CNY 20 off"
   - If e (store-brand item) is true → "Double points"
   - If f (weekend) is true → "Free shipping"
   - If a (first order) is true → "Double points"
   - If b (membership) is true → "Double points"
   - If c (app channel) is true → "Double points"
   - Default to "No promotion" if all conditions fail

## Verification
Confirm promotion matches the first true condition from the shared evaluation order. Validate that "Free shipping" is excluded when d or e are true.

## Constraints / Guardrails
- Strictly follows d > e > f > a > b > c evaluation order
- Cannot override condition prioritization
- Requires all six facts for complete evaluation
- "Double points" applies to multiple conditions (a, b, c)
