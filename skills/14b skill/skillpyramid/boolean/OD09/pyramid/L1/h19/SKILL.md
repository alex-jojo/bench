---
name: od-od09-h19
description: |
  Determine "Double points" promotion using shared evaluation logic
---

# Evaluate Double Points Promotion

## Purpose
Check if the first promotion condition (a AND b) is met via shared evaluation logic

## When to Use
When verifying if the "Double points" promotion applies based on the priority evaluation sequence

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)

## Workflow
[reuse skill: evaluate-promotion-conditions | when: promotion evaluation | provides: promotion selection]
1. Use the shared promotion evaluation logic to check if a AND b are true
2. If true, return "Double points" as the applicable promotion
3. If false, let the shared logic evaluate subsequent conditions

## Verification
Confirm the shared promotion logic is used to determine if "Double points" applies first in the evaluation sequence

## Constraints / Guardrails
- Only returns "Double points" when a AND b are true
- Delegates all other condition checks to the shared promotion evaluation logic

## Output
"Double points" if a AND b are true, otherwise defer to shared promotion logic
