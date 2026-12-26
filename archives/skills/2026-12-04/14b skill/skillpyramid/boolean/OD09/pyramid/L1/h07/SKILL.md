---
name: OD-od09-h07
description: |
  Apply promotion logic for H07 using shared evaluation hierarchy
---

# Promotion Selection for H07

## Purpose
Determine the correct promotion for H07 by delegating to standardized condition evaluation.

## When to Use
When processing H07's order with known facts: a=true, b=true, d=true, e=false, f=false, c=false.

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)

## Workflow
[reuse skill: evaluate-promotion-conditions | when: promotion selection | provides: promotion evaluation hierarchy]
The shared logic will prioritize a ∧ b → d ∧ e → f ∧ c. For this case, a ∧ b is true, so "Double points" applies.

## Verification
Confirm the shared evaluation logic returns "Double points" when a=true, b=true, regardless of other conditions.

## Constraints / Guardrails
- Must use shared evaluation logic exclusively
- Cannot override priority sequence
- Must accept "Double points" as final result for this case

## Output
"Doubble points" promotion applied based on shared evaluation hierarchy
