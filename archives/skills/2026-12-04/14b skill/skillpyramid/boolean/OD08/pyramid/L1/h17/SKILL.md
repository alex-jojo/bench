---
name: OD-od08-h17
description: |
  **Skill for Future Cases:** Apply "Free shipping" when a=1 and c=1, using shared promotion evaluation logic.
---

# Skill for Future Cases

## Purpose
Determine the correct promotion for cases where the customer's first order (a=1) and placed via app (c=1), delegating condition evaluation to a shared atomic skill.

## When to Use
When processing orders where the customer has no prior orders (a=1) and placed the order through the app (c=1), requiring "Free shipping" as the promotion.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)
- Three ordered conditions (including (a AND c) as the first condition)
- Default promotion label ("No promotion")

## Workflow
1. [reuse skill: evaluate-conditions-and-apply-promotion | when: evaluating promotion conditions | provides: promotion label]
   - Conditions: 
     1. (a AND c) → "Free shipping"
     2. (b AND d) → "Double points"
     3. (e OR f) → "CNY 20 off"
   - Default: "No promotion"

## Verification
Confirm the shared skill returns "Free shipping" when a=1 and c=1, and other conditions are evaluated in order if the first is false.

## Constraints / Guardrails
- Assumes the shared skill enforces unique fact usage across conditions.
- Does not handle edge cases beyond a=1 and c=1 explicitly.

## Output
The applied promotion label, prioritizing "Free shipping" when a=1 and c=1.
