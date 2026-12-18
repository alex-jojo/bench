---
name: od-od10-h12
description: |
  Determines promotion for first-time customers using shared condition evaluator
---

# Promotion Determiner for First Orders

## Purpose
Identify promotions for first-time customers by leveraging shared condition evaluation logic with fallback to membership check.

## When to Use
- When determining promotions for customers with no prior orders
- When first-order status takes precedence over other conditions
- When membership status serves as a secondary check

## Inputs / Expected Context
- Customer order facts: a (first order), b (membership), d (subtotal ≥ CNY 200)
- Promotion options: "Double points", "CNY 20 off", "Free shipping"
- Default promotion: "No promotion"

## Workflow
1. [reuse skill: sequential-condition-evaluator | when: first-order check | provides: ordered condition evaluation]
   - Conditions: 
     - a (first order) → "Double points"
     - b (membership) → "CNY 20 off"
     - d (subtotal ≥ CNY 200) → "Free shipping"
   - Default: "No promotion"
2. Return the promotion determined by the first true condition

## Verification
- Confirm "Double points" is applied when a is true
- Validate fallback to "CNY 20 off" when a is false but b is true
- Ensure "No promotion" is used when all conditions fail

## Constraints / Guardrails
- Requires explicit condition ordering
- Cannot handle conditions with overlapping fact usage
- Default must be specified for all condition combinations
- Conditions must use distinct facts as per shared evaluator requirements

## Output
The promotion label determined by the first true condition or the default
