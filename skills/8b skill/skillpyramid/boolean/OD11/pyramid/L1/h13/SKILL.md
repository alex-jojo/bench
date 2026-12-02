---
name: od-od11-h13
description: |
  Applies "No promotion" when specific conditions involving first order, membership, non-app channel, subtotal <200, store-brand items, and weekday placement are all unmet.
---

# Order Evaluation for No Promotion

## Purpose
Determines "No promotion" when specific condition combinations fail to trigger any eligible promotion.

## When to Use
- Order is a first order (a)
- Not placed via app (c)
- Customer is a member (b)
- Subtotal < CNY 200 (d)
- Includes store-brand item (e)
- Placed on weekday (f)

## Inputs / Expected Context
- Observations: a, b, c, d, e, f
- Condition order: a > b > c > d > e > f (as per schema)
- Promotion mapping: a → "Double points", b → "CNY 20 off", c → "Free shipping"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: a, b, c, d, e, f | provides: promotion selection]
2. Validate that all conditions are false
3. Confirm default "No promotion" applies

## Verification
- Confirm no conditions are true
- Ensure "No promotion" is selected as default

## Constraints / Guardrails
- Must use all six facts exactly once
- Default must be "No promotion"
- Condition order must match schema

## Output
"No promotion"
