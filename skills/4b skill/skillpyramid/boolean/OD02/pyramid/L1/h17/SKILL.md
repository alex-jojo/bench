---
name: OD-od02-h17
description: |
  Applies "Double points" promotion when the order includes a store-brand item, using shared condition evaluation logic.
---

# Correct Promotion Assignment for Store-Brand Items

## Purpose
Applies "Double points" promotion when the order includes a store-brand item (e), leveraging shared condition evaluation logic.

## When to Use
When an order includes a store-brand item (e) and condition-based promotion logic is required.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Promotion rules defined by condition priority

## Workflow
1. [reuse skill: condition-based-promotion-assignment when: order facts are provided provides: promotion assignment]
2. The shared skill evaluates conditions in sequence (a → b → c → d → e → f) and applies the first true condition's promotion
3. If the first true condition is e (store-brand item), "Double points" is applied
4. If no conditions are true, "No promotion" is applied as default

## Verification
- Confirm the order facts match the evaluated conditions
- Validate the promotion aligns with the first true condition's rule
- Ensure condition priority is respected

## Constraints / Guardrails
- Conditions must be evaluated in the specified order
- Promotion rules must be explicitly defined for each condition
- "No promotion" applies only when all conditions are false

## Output
The promotion applied based on the first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
