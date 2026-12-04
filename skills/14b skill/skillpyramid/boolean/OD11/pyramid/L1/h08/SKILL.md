---
name: OD-od11-h08
description: |
  Skill for Future Cases with Reused Subtotal Check
---

# Skill for Future Cases

## Purpose
Determine the correct promotion for first-time app orders with store-brand items by reusing the CNY 200 subtotal validation

## When to Use
When evaluating promotion eligibility for first-time app orders (a=TRUE, c=TRUE) with store-brand items (e=TRUE) and subtotal ≥ CNY 200

## Inputs / Expected Context
- Order status (a, c, f)
- Merchandise subtotal value (d)
- Presence of store-brand item (e)
- Promotion conditions hierarchy

## Workflow
1. Verify if order is first-time (a=TRUE) and placed via app (c=TRUE)
2. [reuse skill: check-merchandise-subtotal-for-cny20-off | when: verifying CNY 20 off eligibility | provides: subtotal ≥ CNY 200]
3. Confirm presence of store-brand item (e=TRUE)
4. If subtotal check (step 2) and store-brand item (step 3) are both true, apply "CNY 20 off"
5. If weekend order (f=TRUE) applies, prioritize "Free shipping" over other conditions
6. Default to "No promotion" if all conditions fail

## Verification
Confirm the reuse skill correctly validates subtotal ≥ CNY 200 and that store-brand item (e) is properly evaluated alongside it

## Constraints / Guardrails
- Must evaluate conditions in specified order (Condition 2 prioritized over Condition 3)
- The shared subtotal check only applies to "CNY 20 off" promotion
- Weekend orders (f=TRUE) override other conditions for "Free shipping"

## Output
Promotion label: "CNY 20 off" if Condition 2 applies, "Free shipping" if Condition 3 applies, or "No promotion" otherwise
