---
name: OD-od11-h06
description: |
  Determine when "CNY 20 off" promotion is inapplicable due to non-app order placement despite meeting other conditions
---

# Provisional Skill for H06

## Purpose
Identify orders where "CNY 20 off" promotion is blocked by non-app placement (¬c) even if store-brand item (e) and weekend placement (f) are present

## When to Use
When evaluating promotion eligibility for orders with store-brand items (e) placed on weekends (f) but not via the app (¬c)

## Inputs / Expected Context
- Order placement channel (c)
- Presence of store-brand item (e)
- Order placement day (f)
- Merchandise subtotal (d) [via reuse reference]

## Workflow
1. [reuse skill: check-merchandise-subtotal-for-cny20-off | when: evaluating CNY 20 off promotion | provides: whether subtotal ≥ CNY 200]
2. Confirm the order includes a store-brand item (e) and was placed on a weekend (f)
3. Verify the order was **not** placed via the app (¬c)
4. If all above are true, apply "No promotion" as the CNY 20 off promotion requires app placement (c)

## Verification
- Confirm reuse reference correctly identifies subtotal ≥ CNY 200
- Validate ¬c explicitly excludes "CNY 20 off" promotion
- Ensure e and f are confirmed before applying "No promotion"

## Constraints / Guardrails
- Only applies when e, f, and ¬c are all true
- Ignores other potential promotion conditions (a, b, d)
- Must be evaluated in correct condition order per task definition

## Output
"**No promotion**" when conditions e, f, and ¬c are met despite d ≥ CNY 200
