---
name: od-od04-h12
description: |
  Determines promotion based on first-time member status (a AND b) and delegates subtotal evaluation to a shared skill
---

# Promotion Decision for First-Time Members

## Purpose
Applies "Double points" promotion when a customer has no prior orders (a) and is a member (b), using a shared subtotal evaluation skill.

## When to Use
When evaluating promotions for customers with no prior orders and member status.

## Inputs / Expected Context
- Customer order history (to verify a)
- Membership status (to verify b)
- Order subtotal amount (for delegated subtotal check)

## Workflow
1. Verify customer has no prior orders (a) and is a member (b):
   - [reuse skill: check-subtotal-threshold | when: subtotal threshold evaluation | provides: "Double points" eligibility]
2. If a AND b are true:
   - Apply "Double points" promotion
   - Ignore other conditions (e, f, d)
3. If a AND b are false:
   - Proceed to evaluate other conditions

## Verification
- Confirm "Double points" is applied when a AND b are true
- Validate delegation of subtotal evaluation to check-subtotal-threshold
- Ensure other conditions (e, f, d) are ignored when a AND b are met

## Constraints / Guardrails
- Only evaluates a AND b conditions
- Relies on check-subtotal-threshold for subtotal validation
- Assumes a AND b override all other conditions

## Output
Promotion label: "Double points" if a AND b are true, otherwise continues to next condition
