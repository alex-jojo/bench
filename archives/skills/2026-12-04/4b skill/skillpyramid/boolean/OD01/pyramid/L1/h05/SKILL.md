---
name: OD-od01-h05
description: |
  Applies "CNY 20 off" promotion when merchandise subtotal meets threshold, leveraging generalized condition evaluation.
---

# OD-od01-h05: CNY 20 off Promotion

## Purpose
Applies "CNY 20 off" promotion when merchandise subtotal meets threshold, leveraging generalized condition evaluation.

## When to Use
- When verifying "CNY 20 off" promotion eligibility based on subtotal ≥ CNY 200.
- When the promotion logic depends on condition evaluation in priority order.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app usage), d (subtotal ≥ 200), e (store-brand item), f (weekend).
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion".

## Workflow
[reuse skill: evaluate-promotion-conditions when: d (subtotal ≥ 200) provides: promotion decision]
Apply the promotion result from the evaluation.

## Verification
- Confirm the promotion result matches the expected "CNY 20 off" when d is true.
- Validate that subsequent conditions (e, f) are not evaluated when d is met.

## Constraints / Guardrails
- Delegates to generalized condition evaluation for consistent promotion logic.
- Maintains priority order of condition checks (a → b/c → d/e → f).
- Ensures "No promotion" is only applied when all conditions are false.

## Output
The promotion applied based on the first true condition in the sequence, specifically "CNY 20 off" when d is true.
