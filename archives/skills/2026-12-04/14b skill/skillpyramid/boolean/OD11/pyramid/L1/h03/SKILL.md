---
name: OD-od11-h03
description: |
  **Skill for Instance H03** with reusable subtotal check
---

# Skill for Instance H03

## Purpose
Determine promotion eligibility for orders with first-time customers (a), no store-brand items (¬e), and weekend placements (f), using a reusable subtotal check

## When to Use
When evaluating promotion conditions for orders that:
- Are the customer's first order (a)
- Include no store-brand items (¬e)
- Were placed on a weekend (f)
- Have membership status ¬b and non-app channel ¬c

## Inputs / Expected Context
- Order status flags (a, b, c, e, f)
- Merchandise subtotal value (d)
- Promotion conditions hierarchy

## Workflow
1. Confirm order is first-time (a) and includes no store-brand items (¬e)
2. Verify order was placed on weekend (f)
3. [reuse skill: check-merchandise-subtotal-for-cny20-off | when: merchandise subtotal ≥ CNY 200 | provides: CNY 20 off promotion eligibility]
4. If subtotal < CNY 200 (¬d), and membership status is ¬b and channel is ¬c, apply default "No promotion"

## Verification
Confirm:
- All input flags (a, ¬e, f, ¬b, ¬c) are correctly identified
- Reuse reference correctly evaluates subtotal threshold
- Default "No promotion" applies when all conditions are met

## Constraints / Guardrails
- Only applies when all five conditions (a, ¬e, f, ¬b, ¬c) are true
- Subtotal check delegated to specialized skill
- Does not consider other promotion conditions

## Output
"No promotion" when all conditions are satisfied
