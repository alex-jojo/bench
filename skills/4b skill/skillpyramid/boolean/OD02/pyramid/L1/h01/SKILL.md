---
name: OD-od02-h01
description: |
  Evaluates order conditions to determine the applicable promotion based on sequential condition evaluation.
---

# OD-od02-h01

## Purpose
Applies the first true condition's promotion when evaluating order criteria in sequence.

## When to Use
When determining promotions based on order conditions evaluated in a specific order.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Promotion rules defined by condition priority

## Workflow
[reuse skill: condition-based-promotion-assignment | when: evaluating order conditions | provides: sequential promotion assignment]
1. Delegate condition evaluation to the specialized skill
2. The skill ensures conditions are checked in order: a → b → c → d → e → f
3. Applies the promotion associated with the first true condition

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
