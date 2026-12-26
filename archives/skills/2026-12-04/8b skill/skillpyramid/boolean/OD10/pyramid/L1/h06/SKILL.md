---
name: od-od10-h06
description: |
  Determines promotion based on sequential condition evaluation using shared logic
---

# Promotion Decision for Member App Users

## Purpose
Select the applicable promotion for a member customer using the app by reusing sequential condition evaluation logic.

## When to Use
When a member (b) places an order through the app (c) with a subtotal ≥200 (d), and conditions must be evaluated in sequence to determine promotion.

## Inputs / Expected Context
- Membership status (b)
- App usage (c)
- Subtotal ≥200 (d)
- Store-brand item presence (e)
- Weekend order (f)
- Three ordered conditions and a default promotion label

## Workflow
1. [reuse skill: evaluate-conditions-sequentially | when: conditions are ordered | provides: promotion selection]
2. Conditions:
   - (b and c and d) → Double points
   - (e or f) → Free shipping
   - (a and d) → CNY 20 off
3. Default: No promotion

## Verification
- Confirm promotion matches first true condition or default
- Validate condition order impacts outcome

## Constraints / Guardrails
- Requires explicit condition ordering
- Conditions must map uniquely to promotions
- Default must be specified for all scenarios

## Output
Promotion label determined by sequential condition evaluation
