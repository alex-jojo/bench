---
name: condition-evaluation-order
description: |
  Evaluates promotion eligibility conditions in a fixed priority sequence
---

# Condition Evaluation Order

## Purpose
Checks conditions in a fixed priority sequence to determine applicable promotions.

## When to Use
When evaluating promotions based on customer order characteristics and system rules.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
1. Check if d (subtotal ≥ CNY 200) is true
2. If false, check e (store-brand item)
3. If false, check f (weekend)
4. If false, check a (first order)
5. If false, check b (membership)
6. If false, check c (app channel)
7. Apply promotion corresponding to first true condition
8. If all false, apply "No promotion" default

## Verification
Confirm conditions are evaluated in exact order d > e > f > a > b > c. Validate that no condition is checked more than once.

## Constraints / Guardrails
- Must strictly follow d > e > f > a > b > c evaluation order
- Cannot modify condition prioritization
- Does not include promotion logic - only condition checking
- Requires all six facts to be available for complete evaluation

## Output
[reuse skill: condition-evaluation-order | when: condition evaluation needed | provides: ordered condition checks]
