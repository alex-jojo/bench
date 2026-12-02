---
name: OD-od12-h13
description: |
  Determines "CNY 20 off" promotion eligibility using shared condition evaluation logic.
---

# OD-od12-h13 Promotion Logic

## Purpose
Apply "CNY 20 off" promotion when conditions b (membership), c (app), or d (subtotal ≥ CNY 200) are met, using shared evaluation logic.

## When to Use
When assessing promotion eligibility for an order with conditions b, c, and d, and no store-brand items (e) or weekend orders (f) involved.

## Inputs / Expected Context
- Membership status (`b`)
- Order placement method (`c`)
- Merchandise subtotal (`d`)

## Workflow
1. [reuse skill: condition-evaluation-cny20off | when: b, c, d | provides: promotion eligibility]
2. If "CNY 20 off" is confirmed, apply promotion.
3. If no conditions are met, default to "No promotion".

## Verification
Confirm promotion is applied when any of b, c, or d are true. Validate default behavior when all conditions are false.

## Constraints / Guardrails
- Conditions must follow strict priority: `b` > `c` > `d`.
- Store-brand items (`e`) and weekend orders (`f`) are not evaluated here.
- This skill only handles "CNY 20 off" promotion logic; other promotions are managed separately.

## Output
Promotion label: "CNY 20 off" if conditions b, c, or d are met; otherwise "No promotion".
