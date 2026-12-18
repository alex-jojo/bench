---
name: od-od01-h17
description: |
  Applies "CNY 20 off" promotion when subtotal ≥ CNY 200 (d) and other conditions are false, using shared condition evaluation logic.
---

# OD-od01-h17: Promotion Decision for Subtotal Condition

## Purpose
Applies "CNY 20 off" promotion when subtotal ≥ CNY 200 (d) and other conditions are false, using shared condition evaluation logic.

## When to Use
When determining promotions for orders with subtotal ≥ CNY 200 (d) and no store-brand (e) or weekend (f) factors.

## Inputs / Expected Context
- Fact d: Merchandise subtotal before discounts and shipping ≥ CNY 200
- Fact e: Order includes store-brand item
- Fact f: Order placed on Saturday or Sunday
- Condition order: d → e → f

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: d, e, f | provides: promotion label]

## Verification
Confirm the first true condition in the evaluation sequence triggers the corresponding promotion. Validate default applies when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order
- Cannot be used independently of promotion mapping rules
- Assumes shared evaluation logic from evaluate-promotion-conditions

## Output
The promotion label determined by the first true condition in the evaluation sequence, or the default if none apply.
