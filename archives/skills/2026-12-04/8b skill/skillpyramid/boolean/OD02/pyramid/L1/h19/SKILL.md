---
name: od-od02-h19
description: |
  Applies "Double points" promotion when a, b, and c conditions are true after higher-priority conditions (d, e, f) are evaluated as false.
---

# Promotion Decision for a, b, c Conditions

## Purpose
Applies "Double points" promotion when a customer has zero prior orders, is a member, and ordered via app, after verifying higher-priority conditions (d, e, f) are false.

## When to Use
When evaluating promotions for orders that meet a, b, and c but fail d, e, and f.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions checked | provides: first true condition]
2. If first true condition is a, b, or c (in order), apply "Double points"
3. If all conditions fail, apply "No promotion" default

## Verification
Confirm condition-evaluation-order returns a, b, or c as first true condition. Validate "Double points" is selected when a, b, and c are true.

## Constraints / Guardrails
- Requires condition-evaluation-order to enforce d > e > f > a > b > c priority
- Cannot override condition prioritization
- Only applies when d, e, f are explicitly false
- Assumes all six facts are available for evaluation

## Output
Promotion label: "Double points" (if a, b, or c is first true), "No promotion" (if all false)
