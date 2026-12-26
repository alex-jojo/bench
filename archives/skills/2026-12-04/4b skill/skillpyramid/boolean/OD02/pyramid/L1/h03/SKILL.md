---
name: OD-od02-h03
description: |
  Applies condition-based promotion using a shared evaluation mechanism for orders with store-brand items.
---

# Order with Store-Brand Item Promotion

## Purpose
Applies promotion based on condition evaluation using a shared promotion assignment mechanism.

## When to Use
When an order includes a store-brand item and requires condition-based promotion assignment.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Promotion rules defined by condition priority

## Workflow
[reuse skill: condition-based-promotion-assignment | when: order includes store-brand item (e = true) | provides: condition-based promotion assignment]
1. Delegate promotion evaluation to the shared condition-based promotion assignment skill
2. The skill evaluates conditions in sequence (a → b → c → d → e → f)
3. Applies the promotion associated with the first true condition
4. If no conditions are true, applies "No promotion"

## Verification
- Confirm order facts match the evaluated conditions
- Validate promotion aligns with the first true condition's rule
- Ensure condition priority is respected

## Constraints / Guardrails
- Conditions must be evaluated in the specified order
- Promotion rules must be explicitly defined for each condition
- "No promotion" applies only when all conditions are false

## Output
The promotion applied based on the first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
