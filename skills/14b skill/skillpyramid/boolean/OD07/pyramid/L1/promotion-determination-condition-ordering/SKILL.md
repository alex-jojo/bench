---
name: promotion-determination-condition-ordering
description: |
  Determine the applicable promotion by evaluating three ordered conditions based on six facts (a-f), applying the first matching condition.
---

# Promotion Determination via Ordered Conditions

## Purpose
Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to a fallback if no conditions match.

## When to Use
When determining which promotion applies to an order based on customer status, order details, and merchandise characteristics.

## Inputs / Expected Context
- Six boolean facts: 
  - a: First order (zero prior completed orders)
  - b: Membership status is "Member"
  - c: Order placed through app
  - d: Merchandise subtotal ≥ CNY 200
  - e: Order includes store-brand item
  - f: Order placed on weekend (Saturday/Sunday)

## Workflow
1. Evaluate condition 1 (highest priority) using specific fact combinations (e.g., a AND b AND c)
2. If condition 1 is met, apply corresponding promotion (e.g., "CNY 20 off")
3. If condition 1 fails, evaluate condition 2 (e.g., d AND e)
4. Apply promotion for condition 2 if met
5. If condition 2 fails, evaluate condition 3 (e.g., e AND f)
6. Apply promotion for condition 3 if met
7. If all conditions fail, apply default promotion ("No promotion")

## Verification
Confirm the promotion matches the first applicable condition in the ordered sequence, or the default if no conditions apply.

## Constraints / Guardrails
- Condition order determines priority (earlier conditions override later ones)
- Each condition uses unique fact combinations
- Default promotion applies only when all three conditions fail
- No two conditions share the same fact combination

## Output
Applicable promotion label: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
