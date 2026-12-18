---
name: od-od04-h20
description: |
  Determines promotion based on weekend placement and app usage, reusing subtotal evaluation logic
---

# Weekend App Usage Promotion

## Purpose
Applies "Free shipping" promotion when order is placed on weekend (Saturday/Sunday) and via app, reusing subtotal evaluation logic.

## When to Use
When evaluating promotions based on weekend placement (f) and app usage (c).

## Inputs / Expected Context
- Order placement day (f)
- App usage flag (c)
- Subtotal amount (for shared evaluation)

## Workflow
1. [reuse skill: check-subtotal-threshold | when: subtotal evaluation needed | provides: threshold check]
2. Verify order was placed on weekend (f) and via app (c):
   - If both true, apply "Free shipping"
   - If only f or c true, continue to evaluate other conditions
   - If neither true, use default "No promotion"

## Verification
- Confirm "Free shipping" is applied when f and c are true
- Validate subtotal evaluation logic reuse from check-subtotal-threshold
- Ensure default applies when f, c, and subtotal conditions are false

## Constraints / Guardrails
- Only evaluates weekend (f) and app (c) conditions
- Relies on check-subtotal-threshold for subtotal validation
- Assumes subtotal is calculated before discounts and shipping

## Output
Promotion label: "Free shipping" if f and c are true, otherwise continues to next condition
