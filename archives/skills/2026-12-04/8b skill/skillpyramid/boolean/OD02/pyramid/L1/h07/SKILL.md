---
name: od-od02-h07
description: |
  Applies promotion based on condition evaluation order results
---

# Promotion Decision for Order 7

## Purpose
Applies the correct promotion by evaluating conditions in the specified order and applying instance-specific rules.

## When to Use
When resolving promotions for orders with known condition truth values and evaluation priority.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
1. [reuse skill: condition-evaluation-order | when: checking condition priority | provides: condition order result]
2. Use the evaluation result to determine promotion:
   - If d is true → "CNY 20 off"
   - If e is true → "Free shipping"
   - If f is true → "Double points"
   - If a is true → "Double points"
   - If b is true → "Double points"
   - If c is true → "Free shipping" (but feedback rules this out)
   - Default → "No promotion"

## Verification
Confirm conditions are evaluated in d > e > f > a > b > c order. Validate promotion matches first true condition.

## Constraints / Guardrails
- Must use shared condition evaluation order
- Cannot override promotion logic from condition-evaluation-order
- Requires all six facts for complete evaluation
- "Free shipping" is explicitly ruled out by feedback

## Output
Promotion label: "CNY 20 off" (if d is first), "Free shipping" (if e/f is first), "Double points" (if a/b is first), or "No promotion"
