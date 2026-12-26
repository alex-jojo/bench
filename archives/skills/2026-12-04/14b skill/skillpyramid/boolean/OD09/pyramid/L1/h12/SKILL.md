---
name: od-od09-h12
description: |
  Confirm "No promotion" when membership (b) is true but subtotal < CNY 200 (¬d) and no store-brand items (¬e), using shared promotion evaluation logic.
---

# Confirm No Promotion for H12 Case

## Purpose
Verify that "CNY 20 off" does not apply when membership is true but subtotal and store-brand conditions are unmet, leveraging shared promotion evaluation logic.

## When to Use
When confirming that "CNY 20 off" is invalid for a member with subtotal < CNY 200 and no store-brand items, but other promotions may still be valid.

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)
- Observation: b = true, d = false, e = false

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: promotion selection | provides: ordered condition evaluation]
2. Confirm the shared logic evaluates a AND b → d AND e → f AND c in priority order
3. Verify that with b = true, d = false, e = false, the evaluation defaults to "No promotion" unless f AND c are true

## Verification
Ensure the shared promotion evaluation correctly skips "CNY 20 off" when d AND e are false, even if f AND c might be true.

## Constraints / Guardrails
- Must follow the shared promotion evaluation priority sequence
- Cannot assume a = false or other unobserved facts
- Only confirm "No promotion" when all promotion conditions are explicitly false

## Output
Validation that "CNY 20 off" is correctly ruled out under the given conditions, with "No promotion" as the final result
