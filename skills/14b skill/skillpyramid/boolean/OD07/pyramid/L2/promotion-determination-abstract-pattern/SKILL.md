---
name: promotion-determination-abstract-pattern
description: |
  Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to a fallback if no conditions match.
---

# Promotion Determination via Ordered Conditions

## Purpose
Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to a fallback if no conditions match. This abstract pattern underlies all concrete promotion determination implementations.

## When to Use
When determining which promotion applies to an order based on customer status, order details, and merchandise characteristics, following a prioritized condition evaluation structure.

## Inputs / Expected Context
- Six boolean facts: 
  - a: First order (zero prior completed orders)
  - b: Membership status is "Member"
  - c: Order placed through app
  - d: Merchandise subtotal ≥ CNY 200
  - e: Order includes store-brand item
  - f: Order placed on weekend (Saturday/Sunday)

## Workflow
1. Define three prioritized conditions using unique combinations of the six facts (a-f)
2. Evaluate conditions in sequence, applying the first matching condition
3. If no conditions match, apply the default promotion ("No promotion")

## Verification
Confirm the promotion matches the first applicable condition in the ordered sequence, or the default if no conditions apply.

## Constraints / Guardrails
- Condition order determines priority (earlier conditions override later ones)
- Each condition uses unique fact combinations
- Default promotion applies only when all three conditions fail
- No two conditions share the same fact combination

## Output
Applicable promotion label: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
