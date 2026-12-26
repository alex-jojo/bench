---
name: od-od10-h13
description: |
  Determine promotion for first order app users using sequential condition evaluation
---

# Determine Promotion for First Order App Users

## Purpose
Identify the promotion for customers with first orders placed via the app by leveraging sequential condition evaluation.

## When to Use
When a customer has a first order (a) and placed the order through the app (c), triggering the "Double points" promotion.

## Inputs / Expected Context
- Customer's first order status (a)
- App order placement (c)
- Store-brand item (e)
- Subtotal ≥ CNY 200 (d)
- Order day (f)
- Default promotion ("No promotion")

## Workflow
1. [reuse skill: evaluate-conditions-sequentially | when: conditions are evaluated in order | provides: first true condition's promotion]
2. The promotion is determined by the first true condition from the sequential evaluation process

## Verification
- Confirm "Double points" is applied when a AND c are true
- Validate default promotion when all conditions fail

## Constraints / Guardrails
- Requires explicit condition ordering in the referenced skill
- Assumes "Double points" is the correct promotion for a AND c
- Does not handle condition overrides beyond the shared evaluation

## Output
Promotion label determined by condition evaluation ("Double points" or default)
