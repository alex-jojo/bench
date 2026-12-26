---
name: od-od09-h02
description: |
  Determine promotion label when order is first (a), app-placed (c), and subtotal ≥ CNY 200 (d), delegating to shared promotion evaluation logic.
---

# Evaluate Promotion for First-Order App Customer with Subtotal ≥ 200

## Purpose
Determine the correct promotion label when a = true, c = true, and d = true, using a standardized condition evaluation sequence.

## When to Use
When processing an order that is the customer's first (a = true), placed via the app (c = true), and has a merchandise subtotal ≥ CNY 200 (d = true).

## Inputs / Expected Context
- Boolean values for facts a (first order), c (app), d (subtotal ≥ 200)
- Facts b (member), e (store-brand), f (weekend) are not available in this context

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: a=true,c=true,d=true | provides: promotion label]
2. The shared skill will evaluate conditions in priority order: a AND b → d AND e → f AND c → default

## Verification
Confirm the promotion label matches the output of evaluate-promotion-conditions when given a=true, c=true, d=true, and the other facts (b, e, f) are unknown.

## Constraints / Guardrails
- Must delegate evaluation entirely to evaluate-promotion-conditions
- Cannot override the shared skill's condition priority sequence
- Must accept that b, e, f values are not available for this specific input context

## Output
The promotion label determined by evaluate-promotion-conditions (either "Double points", "Free shipping", "CNY 20 off", or "No promotion")
