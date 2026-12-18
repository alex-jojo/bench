---
name: od-od01-h13
description: |
  Determines promotion for app orders using shared condition evaluation logic
---

# OD-od01-h13: Promotion Rule for App Orders with Subtotal

## Purpose
Applies "CNY 20 off" promotion when the order is placed via the app (**c**) and the subtotal is ≥ CNY 200 (**d**). Delegates condition evaluation to a shared skill.

## When to Use
When determining promotions for orders placed via the app with a subtotal ≥ CNY 200, using shared condition evaluation for d, e, and f.

## Inputs / Expected Context
- Fact c: Order placed through the app
- Fact d: Merchandise subtotal before discounts and shipping ≥ CNY 200
- Fact e: Order includes store-brand item
- Fact f: Order placed on Saturday or Sunday

## Workflow
1. Check if fact **c** (app usage) is true.
2. If **c** is true, evaluate conditions using [reuse skill: evaluate-promotion-conditions | when: d, e, f | provides: condition sequence evaluation].
3. If the shared evaluation returns "CNY 20 off" (from fact **d**), apply the promotion.
4. If no conditions are met, apply default "No promotion".

## Verification
Confirm "CNY 20 off" is applied when **c** and **d** are true. Validate default behavior when conditions are false.

## Constraints / Guardrails
- Requires shared condition evaluation for d, e, f
- Cannot be used independently of the shared skill
- Only applies when **c** is true

## Output
The promotion label determined by the shared condition evaluation, or "No promotion" if no conditions are met.
