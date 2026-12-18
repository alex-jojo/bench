---
name: od-od04-h05
description: |
  Evaluates promotion based on customer conditions and default fallback
---

# Promotion Evaluation

## Purpose
Determines applicable promotion by checking customer conditions in sequence and applying default when none match.

## When to Use
When evaluating promotions based on customer order characteristics and predefined conditions.

## Inputs / Expected Context
- Customer order data including:
  - First order status (a)
  - Membership status (b)
  - App order (c)
  - Subtotal ≥ CNY 200 (d)
  - Store-brand item (e)
  - Weekend order (f)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. Check if customer is a first order (`a=true`):
   - [reuse skill: check-subtotal-threshold | when: evaluating subtotal threshold | provides: Double points promotion check]
   - If true, apply "Double points" promotion
2. If first order check fails, check membership status (`b=true`):
   - If true, apply "CNY 20 off" promotion
3. If membership check fails, check if order was placed on weekend (`f=true`):
   - If true, apply "Free shipping" promotion
4. If all specific conditions fail, apply default "No promotion"

## Verification
- Confirm "Double points" is applied when `a=true` and subtotal ≥ CNY 200
- Validate "CNY 20 off" applies when `b=true` and prior conditions fail
- Ensure "Free shipping" triggers with `f=true` when earlier conditions are false
- Verify "No promotion" defaults when all conditions (a, b, f) are false

## Constraints / Guardrails
- Only evaluates conditions in specified order
- Does not handle subtotal calculations directly
- Assumes subtotal threshold evaluation is handled by dedicated skill
- Requires complete condition evaluation sequence to determine final promotion

## Output
Promotion label: "Double points", "CNY 20 off", "Free shipping", or "No promotion" based on condition evaluation
