---
name: od-od10-h10
description: |
  Determines promotion based on sequential condition checks using the sequential-condition-evaluator skill
---

# Promotion Decision for Non-Eligible Orders

## Purpose
Identify the applicable promotion for orders that don't meet standard eligibility criteria by evaluating sequential conditions.

## When to Use
- For orders that don't qualify for standard promotions
- When multiple conditions could apply but only the first true one matters
- When default behavior is required if no conditions are met

## Inputs / Expected Context
- Order details including: 
  - a: First order status
  - c: App placement
  - d: Subtotal amount
  - e: Store-brand item
  - f: Weekend placement
- Promotion options: ["Double points", "CNY 20 off", "Free shipping", "No promotion"]

## Workflow
1. [reuse skill: sequential-condition-evaluator | when: (a is true) and (c is true) and (d is true) | provides: promotion decision]
2. If any condition is true, apply the corresponding promotion
3. If all conditions are false, default to "No promotion"

## Verification
- Confirm promotion is determined by the first true condition
- Validate "No promotion" is used when all conditions fail
- Ensure conditions are evaluated in the specified order

## Constraints / Guardrails
- Conditions must be explicitly ordered
- Each condition must use distinct facts
- Default must be specified for all condition combinations
- Cannot handle conditions with overlapping fact usage

## Output
The promotion label determined by the first true condition or the default
