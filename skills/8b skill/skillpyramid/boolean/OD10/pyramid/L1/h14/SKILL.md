---
name: od-od10-h14
description: |
  Applies "Double points" promotion when the customer's first order (a = true) via sequential condition evaluation.
---

# First Order Promotion Checker

## Purpose
Check if the customer's first order condition (a = true) applies, triggering "Double points" promotion through sequential condition evaluation.

## When to Use
- When determining promotions for first-time orders
- When condition a (first order) should override other promotions
- When sequential condition checking is required

## Inputs / Expected Context
- Fact a (customer's first order)
- Promotion mapping for condition a: "Double points"
- Default promotion: "No promotion"

## Workflow
[reuse skill: sequential-condition-evaluator | when: a = true | provides: Double points promotion]
1. Evaluate condition a (customer's first order)
2. If true, apply "Double points" promotion via sequential-condition-evaluator
3. If false, default to "No promotion" per sequential-condition-evaluator

## Verification
- Confirm "Double points" is applied when a = true
- Validate default behavior when a = false
- Ensure condition evaluation order follows sequential-condition-evaluator rules

## Constraints / Guardrails
- Only condition a is evaluated here
- Must use sequential-condition-evaluator for condition ordering
- Cannot handle overlapping conditions or multiple promotions
- Default "No promotion" applies if a is false

## Output
The promotion label determined by the first true condition or the default
