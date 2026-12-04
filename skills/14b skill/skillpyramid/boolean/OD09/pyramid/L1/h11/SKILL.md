---
name: od-od09-h11
description: |
  Determine "Double points" promotion based on first-order membership status using shared evaluation logic.
---

# Evaluate Double Points Promotion

## Purpose
Apply "Double points" promotion when the customer is a first-time member (a AND b), using a shared promotion evaluation hierarchy.

## When to Use
When checking if the first condition (a AND b) in the promotion evaluation sequence applies to the current order.

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: promotion evaluation needed | provides: promotion selection]
2. If the shared evaluation returns "Double points", apply it
3. Otherwise, follow the shared evaluation's fallback logic for other promotions

## Verification
Confirm the shared evaluation correctly identifies "Double points" when a AND b are true, and follows the priority sequence for other conditions.

## Constraints / Guardrails
- Must use the shared promotion evaluation logic for all condition checks
- Cannot override the priority sequence defined in the shared skill
- Default promotion logic is handled by the shared evaluation

## Output
"Double points" if a AND b are true, otherwise the result of the shared promotion evaluation
