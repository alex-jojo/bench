---
name: od-od02-h04
description: |
  Applies the "No promotion" default when all conditions fail validation
---

# Promotion Default Application

## Purpose
Applies the "No promotion" default when no qualifying conditions are met.

## When to Use
When all order conditions (a, b, c, d, e, f) are false, triggering the default promotion.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions are checked | provides: ordered condition verification]
2. If condition-evaluation-order returns no conditions met, apply "No promotion" default

## Verification
Confirm "No promotion" is applied only when all conditions are false. Validate that condition evaluation order is enforced through the reused skill.

## Constraints / Guardrails
- Must rely on condition-evaluation-order for condition checking
- Cannot override promotion logic
- Requires all six facts for complete evaluation
- Default is only applicable when no conditions are satisfied

## Output
[reuse skill: condition-evaluation-order | when: condition evaluation needed | provides: ordered condition checks]
