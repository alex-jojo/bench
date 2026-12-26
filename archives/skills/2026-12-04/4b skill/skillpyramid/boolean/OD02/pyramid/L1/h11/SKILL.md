---
name: OD-od02-h11
description: |
  Applies "Double points" promotion when an order includes a store-brand item and was placed on a weekend (Saturday/Sunday).
---

# Condition-Based Promotion for Store-Brand Weekend Orders

## Purpose
Applies "Double points" promotion when an order includes a store-brand item and was placed on a weekend.

## When to Use
When evaluating orders that include a store-brand item and were placed on Saturday or Sunday.

## Inputs / Expected Context
- Order facts: e (store-brand item), f (weekend placement)
- Promotion rules defined by condition priority

## Workflow
[reuse skill: condition-based-promotion-assignment | when: e and f | provides: first true condition's promotion]
Evaluate order conditions in sequence. If e and f are true, apply "Double points".

## Verification
- Confirm the order includes a store-brand item (e) and was placed on a weekend (f)
- Validate the promotion aligns with the first true condition's rule
- Ensure condition priority is respected

## Constraints / Guardrails
- Conditions must be evaluated in the specified order
- "Double points" applies only when e and f are true
- "No promotion" applies if no conditions are met

## Output
The promotion applied based on the first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
