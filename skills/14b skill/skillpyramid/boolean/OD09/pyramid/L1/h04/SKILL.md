---
name: OD-od09-h04
description: |
  Validate "Double points" promotion eligibility using shared condition evaluation for first-order Members.
---

# Evaluate Double Points Promotion

## Purpose
Confirm "Double points" is triggered exclusively when the customer is a Member with no prior orders, using standardized promotion evaluation logic.

## When to Use
When verifying if the `a AND b` condition (first order + membership) triggers "Double points" through shared evaluation, excluding other promotions.

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)
- Reuse reference to `evaluate-promotion-conditions` skill

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: promotion evaluation needed | provides: promotion result]
2. If the shared evaluation returns "Double points", confirm this is the valid promotion for this context.
3. If the result is any other promotion, this skill's condition is not met.

## Verification
Ensure the shared promotion evaluation is called first, and only "Double points" is considered valid for this skill's context.

## Constraints / Guardrails
- Only validates the `a AND b` condition via shared evaluation
- Explicitly excludes other promotions (Free shipping, CNY 20 off)
- Shared evaluation must be called before local validation

## Output
"Double points" if shared evaluation confirms it, otherwise this skill's condition is not met
