---
name: od-od10-h17
description: |
  Skill for determining promotion based on ordered conditions and default fallback
---

# OD-od10-h17 Promotion Logic

## Purpose
Select the applicable promotion based on ordered conditions and a default fallback when all conditions are false.

## When to Use
When evaluating promotions for orders that meet specific customer and order criteria.

## Inputs / Expected Context
- Customer membership status (b)
- Order placement method (c)
- First order status (a)
- Subtotal threshold (d)
- Store-brand item presence (e)
- Order day (f)
- Default promotion label ("No promotion")

## Workflow
1. [reuse skill: evaluate-conditions-sequentially | when: conditions are ordered | provides: first true condition's promotion]
   - Conditions:
     1. (b AND c) → "CNY 20 off"
     2. (d AND e) → "Free shipping"
     3. (f) → "Double points"
   - Default: "No promotion"
2. Return the promotion determined by the first true condition or the default

## Verification
- Confirm "CNY 20 off" is applied when b and c are true (even if other conditions are also true)
- Validate default behavior when all conditions are false

## Constraints / Guardrails
- Conditions must be explicitly ordered
- Each condition must map to a unique promotion
- Default must be specified for all condition combinations

## Output
The promotion label determined by the first true condition or the default
