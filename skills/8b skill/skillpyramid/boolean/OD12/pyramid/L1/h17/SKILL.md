---
name: OD-od12-h17
description: |
  Determines promotion for instance H17 using shared condition-evaluation-cny20off logic for CNY 20 off promotion.
---

# Promotion Evaluation for Instance H17

## Purpose
Evaluate promotion eligibility for an order by checking conditions in priority order: first order (a), then CNY 20 off (via shared logic), then free shipping (d/e/f).

## When to Use
When determining promotion eligibility for an order, check conditions in the priority order: first order (a) > CNY 20 off (b/c/d) > free shipping (d/e/f).

## Inputs / Expected Context
- Customer is first order (a)
- Membership status (b)
- Order placement method (c)
- Merchandise subtotal (d)
- Store-brand item (e)
- Weekend order (f)

## Workflow
1. Check if the customer's first order (a). If true, apply **"Double points"**.
2. If a is false, evaluate CNY 20 off promotion using [reuse skill: condition-evaluation-cny20off | when: b/c/d | provides: CNY 20 off eligibility].
3. If CNY 20 off is not applicable, check if (d OR e OR f). If true, apply **"Free shipping"**.
4. If all conditions are false, return **"No promotion"**.

## Verification
Confirm "Double points" applies when a is true. Validate CNY 20 off is applied via shared logic when b/c/d conditions are met. Ensure free shipping is applied when (d/e/f) is true and CNY 20 off is not applicable. Default to "No promotion" when all conditions fail.

## Constraints / Guardrails
- Conditions must be evaluated in strict order: a > CNY 20 off > free shipping.
- Store-brand items (e) and weekend orders (f) are only evaluated after CNY 20 off logic.
- This skill delegates CNY 20 off logic to the shared skill for consistency.

## Output
Promotion label: "Double points" if a is true, "CNY 20 off" if shared logic applies, "Free shipping" if (d/e/f) is true and CNY 20 off is not applicable, otherwise "No promotion".
