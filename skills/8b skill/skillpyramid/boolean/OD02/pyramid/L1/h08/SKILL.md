---
name: od-od02-h08
description: |
  Determines promotion based on condition evaluation order using shared atomic capability
---

# Promotion Determination for Order Instances

## Purpose
Applies promotion rules by leveraging shared condition evaluation order to determine applicable offers.

## When to Use
When assessing promotions for orders with specific customer and product characteristics.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
1. [reuse skill: condition-evaluation-order | when: condition checks | provides: ordered condition results]
2. Use evaluation results to select promotion:
   - If d is true → "CNY 20 off"
   - If e is true → "Free shipping"
   - If f is true → "Double points"
   - If a is true → "Double points"
   - If b is true → "Double points"
   - If c is true → "Double points"
   - Otherwise → "No promotion"

## Verification
Confirm promotion selection matches condition evaluation order. Validate "No promotion" when all conditions fail.

## Constraints / Guardrails
- Relies on condition-evaluation-order for strict d > e > f > a > b > c priority
- Cannot alter condition prioritization
- Requires all six facts for complete evaluation
- Does not include promotion logic - only condition checking delegation

## Output
[reuse skill: condition-evaluation-order | when: condition evaluation needed | provides: ordered condition checks]
