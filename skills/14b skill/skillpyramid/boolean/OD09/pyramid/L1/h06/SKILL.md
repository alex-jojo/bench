---
name: od-od09-h06
description: |
  Apply promotion based on shared evaluation logic with priority to first-order member status
---

# Apply Promotion via Shared Evaluation

## Purpose
Determine the correct promotion by delegating to a shared evaluation sequence that prioritizes first-order member status, then store-brand subtotal, then weekend app orders.

## When to Use
When processing an order where the promotion must be selected based on the standardized condition hierarchy: first-order member status (a AND b), then store-brand subtotal (d AND e), then weekend app order (f AND c).

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)

## Workflow
[reuse skill: evaluate-promotion-conditions | when: promotion selection | provides: condition-based promotion evaluation]
- Delegate evaluation to the shared `evaluate-promotion-conditions` skill, which prioritizes:
  1. a AND b → "Double points"
  2. d AND e → "Free shipping"
  3. f AND c → "CNY 20 off"
  4. Default to "No promotion" if none apply

## Verification
Confirm the shared evaluation sequence is followed exactly: a AND b > d AND e > f AND c > default.

## Constraints / Guardrails
- Must use the shared promotion evaluation logic
- Cannot override the priority sequence
- Must accept the output from the shared evaluation

## Output
The first matching promotion from the shared sequence: "Double points", "Free shipping", "CNY 20 off", or "No promotion"
