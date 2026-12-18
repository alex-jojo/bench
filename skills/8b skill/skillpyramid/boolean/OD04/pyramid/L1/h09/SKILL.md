---
name: od-od04-h09
description: |
  Determines promotion based on first order (a) and member status (b) conditions, reusing subtotal threshold evaluation logic
---

# Promotion Decision for First Order Members

## Purpose
Applies "Double points" promotion when a customer's first order (a) and member status (b) are both true, using shared subtotal evaluation logic.

## When to Use
When evaluating promotions for customers with zero prior orders and "Member" status.

## Inputs / Expected Context
- Customer order history (zero completed orders)
- Membership status ("Member")
- Merchandise subtotal (for shared evaluation)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. Check if [reuse skill: check-subtotal-threshold | when: subtotal evaluation | provides: threshold check]
2. If a (first order) AND b (member) are true, apply "Double points" promotion
3. If first condition fails, evaluate subsequent conditions (e.g., d OR f)
4. If all conditions fail, default to "No promotion"

## Verification
- Confirm "Double points" is applied when a AND b are true
- Validate subtotal threshold logic is reused from check-subtotal-threshold
- Ensure correct prioritization of conditions

## Constraints / Guardrails
- Only evaluates a AND b conditions directly
- Relies on check-subtotal-threshold for subtotal validation
- Assumes proper order of condition evaluation

## Output
Promotion label: "Double points" if a AND b are true, otherwise evaluates next conditions
