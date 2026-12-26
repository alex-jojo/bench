---
name: OD-od09-h05
description: |
  Apply "Double points" promotion if the customer is a first-time order and member, using shared promotion evaluation logic.
---

# Evaluate Double Points Promotion

## Purpose
Determine if the "Double points" promotion applies by checking if the customer is a first-time order and a member, using a shared evaluation hierarchy.

## When to Use
When the customer's first order (a) and membership status (b) need to be checked as the top priority for promotion selection.

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)

## Workflow
[reuse skill: evaluate-promotion-conditions | when: promotion selection | provides: condition-based promotion evaluation]
- The shared promotion evaluation logic will prioritize checking a AND b → d AND e → f AND c in sequence.

## Verification
Confirm the shared evaluation logic correctly identifies "Double points" when a AND b are true, overriding other conditions.

## Constraints / Guardrails
- Relies on the shared promotion evaluation hierarchy
- Does not independently verify conditions beyond the first priority check
- Assumes the shared logic correctly handles default fallbacks

## Output
"Double points" promotion if a AND b are true; otherwise, the result from the shared evaluation hierarchy
