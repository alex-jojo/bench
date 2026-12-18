---
name: od-od01-h12
description: |
  Applies "Free shipping" promotion when weekend (f) is true using shared condition evaluation logic.
---

# OD-od01-h12 Promotion Evaluation

## Purpose
Applies "Free shipping" promotion when order is placed on weekend (f) using shared condition evaluation logic. Leverages standardized condition checking for facts d, e, and f.

## When to Use
When determining promotions for orders placed on weekends with subtotal ≥ CNY 200, using shared condition evaluation logic.

## Inputs / Expected Context
- Fact f: Order placed on Saturday or Sunday
- Fact d: Merchandise subtotal before discounts and shipping ≥ CNY 200
- Fact e: Order includes store-brand item
- Condition order: d → e → f (as defined in shared logic)

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: d, e, f | provides: condition evaluation]
2. If the evaluation result is "Free shipping", apply "Free shipping" promotion.
3. If the evaluation result is "CNY 20 off", apply "CNY 20 off" promotion.
4. If the evaluation result is "Double points", apply "Double points" promotion.
5. If the evaluation result is "No promotion", apply "No promotion" default.

## Verification
Confirm "Free shipping" is applied when weekend (f) is true. Validate other promotions apply based on shared condition order.

## Constraints / Guardrails
- Must use shared condition evaluation logic from evaluate-promotion-conditions
- Condition order must follow d → e → f as defined in shared logic
- Cannot be used independently of promotion mapping rules

## Output
The promotion label determined by the first true condition in the evaluation sequence, or the default if none apply.
