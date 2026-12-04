---
name: od-od08-h14-logic
description: |
  **Skill:** Apply "Free shipping" when merchandise subtotal ≥ CNY 200 and order includes store-brand item
---

# Free Shipping Promotion Logic

## Purpose
Determine if the "Free shipping" promotion applies based on the ordered condition involving facts d and e.

## When to Use
When evaluating promotion eligibility for an order with a merchandise subtotal ≥ CNY 200 and a store-brand item.

## Inputs / Expected Context
- Boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)
- Three ordered conditions:
  1. d AND e → "Free shipping"
  2. [reuse skill: evaluate-conditions-and-apply-promotion | when: other conditions | provides: fallback promotion evaluation]
  3. [reuse skill: evaluate-conditions-and-apply-promotion | when: default condition | provides: default promotion]

## Workflow
1. Define the first condition as (d AND e) → "Free shipping"
2. Define the second and third conditions using the shared evaluation logic for other promotions and the default
3. [reuse skill: evaluate-conditions-and-apply-promotion | when: ordered conditions and default | provides: promotion application]

## Verification
Confirm "Free shipping" is applied when d and e are true, and other promotions are evaluated through the shared logic if the first condition fails.

## Constraints / Guardrails
- Facts d and e must be used only in the first condition
- The shared evaluation logic must handle the remaining conditions and default

## Output
The applied promotion label ("Free shipping", or result from shared evaluation)
