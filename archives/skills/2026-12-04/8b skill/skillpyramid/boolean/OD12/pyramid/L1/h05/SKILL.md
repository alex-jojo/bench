---
name: od-od12-h05
description: |
  Determines promotion for instance h05 using shared condition evaluation logic
---

# Promotion Evaluation for Instance H05

## Purpose
Evaluate promotion eligibility for an order by reusing the shared condition evaluation logic for "CNY 20 off" promotions.

## When to Use
When determining promotions for an order that includes a store-brand item (e), was placed through the app (c), and on a Saturday (f), while considering membership status (b) and subtotal (d).

## Inputs / Expected Context
- Membership status (`b`)
- Order placement method (`c`)
- Merchandise subtotal (`d`)
- Store-brand item presence (`e`)
- Order day (`f`)

## Workflow
1. [reuse skill: condition-evaluation-cny20off | when: b, c, d | provides: CNY 20 off eligibility]
2. If "CNY 20 off" is applied, return that promotion.
3. If not, evaluate store-brand item (e) and Saturday (f) conditions separately:
   - If e is true and f is false, apply "Double points".
   - If f is true and e is false, apply "Free shipping".
   - If both e and f are true, prioritize "Double points" based on membership status.
4. If all conditions fail, return "No promotion".

## Verification
Confirm promotion is applied based on shared condition logic for "CNY 20 off" and instance-specific rules for store-brand and weekend orders. Validate that "No promotion" is only returned when all conditions fail.

## Constraints / Guardrails
- Must strictly follow the shared condition priority: `b` > `c` > `d`.
- Store-brand (e) and weekend (f) conditions are evaluated only if CNY 20 off is not applicable.
- This skill assumes other promotion logic (e.g., "Double points", "Free shipping") is handled separately.

## Output
Promotion label: "CNY 20 off" (via shared logic), "Double points", "Free shipping", or "No promotion".
