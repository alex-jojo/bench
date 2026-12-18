---
name: od-od01-h02
description: |
  Applies "CNY 20 off" promotion when shared condition evaluation returns this label.
---

# Apply CNY 20 Off Promotion

## Purpose
Applies the "CNY 20 off" promotion when the shared condition evaluation logic returns this label.

## When to Use
When determining promotions for orders that meet the conditions defined in evaluate-promotion-conditions.

## Inputs / Expected Context
- Fact d: Merchandise subtotal before discounts and shipping ≥ CNY 200
- Fact e: Order includes store-brand item
- Fact f: Order placed on Saturday or Sunday
- Reuse shared condition evaluation logic from evaluate-promotion-conditions

## Workflow
[reuse skill: evaluate-promotion-conditions | when: d, e, f conditions are evaluated | provides: promotion decision]
If the shared evaluation returns "CNY 20 off", apply this promotion.

## Verification
Confirm "CNY 20 off" is applied when the shared evaluation logic identifies this as the first true condition.

## Constraints / Guardrails
- Must reuse shared condition evaluation logic
- Cannot override promotion mapping rules
- Only applies when shared logic returns "CNY 20 off"

## Output
"CNY 20 off" promotion label when shared evaluation returns this result, or default if conditions are false
