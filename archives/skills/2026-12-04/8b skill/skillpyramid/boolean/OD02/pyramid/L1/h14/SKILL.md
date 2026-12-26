---
name: od-od02-h14
description: |
  Determines promotion for instance H14 using condition evaluation order
---

# Promotion Determination for Instance H14

## Purpose
Applies promotion logic for instance H14 by leveraging the shared condition evaluation order to select the correct promotion.

## When to Use
When evaluating promotions for orders where the merchandise subtotal is ≥ CNY 200 and the customer is not a first-time order.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions are checked | provides: condition priority sequence]
2. Based on the first true condition from the evaluation, apply:
   - "CNY 20 off" if d (subtotal ≥ CNY 200) was first true
   - "Double points" if a (first order) was first true
   - "No promotion" if all conditions were false

## Verification
Confirm that the condition evaluation order is strictly followed (d > e > f > a > b > c) and that promotions are applied based on the first true condition.

## Constraints / Guardrails
- Must strictly follow the shared condition evaluation order
- Cannot override promotion logic defined in the shared skill
- Requires all six facts to be available for complete evaluation
- Only applies to orders where d and a are relevant conditions

## Output
[reuse skill: condition-evaluation-order | when: condition evaluation needed | provides: ordered condition checks]
