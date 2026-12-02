---
name: od-od09-h07
description: |
  Applies "Double points" promotion for new members based on condition evaluation
---

# Promotion Decision for New Members

## Purpose
Applies the "Double points" promotion to new members when condition a (first order) is met through a standardized condition evaluation workflow.

## When to Use
When determining promotions for orders where the customer is a new member (a: true) and has specific order characteristics.

## Inputs / Expected Context
- Customer order details including first order status (a), membership (b), app usage (c), subtotal (d), store-brand items (e), and order day (f)
- Promotion mapping rules (e.g., a → Double points)

## Workflow
[reuse skill: condition-evaluation-sequence | when: conditions a-f are checked | provides: promotion decision]
1. Trigger the condition-evaluation-sequence skill to assess conditions a-f in order
2. The first true condition determines the promotion application
3. For this instance, condition a (first order) is true, mapping to "Double points"

## Verification
Confirm the promotion aligns with the first true condition in the evaluation sequence. Validate that conditions are checked in the specified order.

## Constraints / Guardrails
- Relies on the condition-evaluation-sequence skill for condition checking
- Assumes promotion mappings are defined in the referenced skill
- Maintains order of condition evaluation as specified

## Output
The promotion applied based on the first true condition in the evaluation sequence
