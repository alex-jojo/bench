---
name: od-od09-h09
description: |
  Determine promotion eligibility using shared condition evaluation logic.
---

# Evaluate Promotion for Double Points

## Purpose
Check if "Double points" applies by delegating to shared promotion evaluation logic.

## When to Use
When determining if a customer qualifies for "Double points" based on first-order membership (a AND b).

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)

## Workflow
[reuse skill: evaluate-promotion-conditions | when: promotion selection | provides: promotion label]

## Verification
Confirm the shared evaluation sequence (a AND b > d AND e > f AND c) is used to determine the label.

## Constraints / Guardrails
- Does not override the shared evaluation hierarchy
- Only applies "Double points" if a AND b are true in the sequence

## Output
The promotion label determined by the shared evaluation logic, prioritizing "Double points" when applicable
