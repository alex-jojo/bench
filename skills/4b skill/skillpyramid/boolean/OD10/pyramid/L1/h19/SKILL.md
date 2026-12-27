---
name: OD-od10-h19
description: |
  A specific order scenario where the customer is a first-order buyer (a = true) but not a member (b = false), placed via the website (c = false), with a subtotal of 86 CNY (d = false), third-party brands only (e = false), and ordered on Wednesday (f = false).
---

# OD-od10-h19

## Purpose
Evaluate promotions based on sequential conditions using a shared framework to ensure all six facts are used exactly once.

## When to Use
- When determining promotions for a first-order customer with specific facts
- When conditions must be evaluated in sequence with AND logic
- When all six facts (a, b, c, d, e, f) must be used exactly once across conditions

## Inputs / Expected Context
- Three conditions, each combining two distinct facts with AND logic
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator when: a AND b, d AND e, c AND f provides: promotion]
If the first condition (a AND b) is true, apply "Double points". If false, evaluate the second condition (d AND e) for "CNY 20 off". If false, evaluate the third condition (c AND f) for "Free shipping". If all are false, apply "No promotion".

## Verification
- Confirm the first true condition in the sequence
- Validate that all six facts are used exactly once
- Ensure conditions are evaluated in the specified order

## Constraints / Guardrails
- Conditions must use two distinct facts each with AND logic
- All six facts must be used exactly once across conditions
- Conditions must be evaluated in the specified order
- Default promotion applies only when all conditions are false

## Output
The promotion applied based on the first true condition in the sequence, or the default promotion if none are true.
