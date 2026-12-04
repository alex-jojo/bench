---
name: multi-select-gb03-r08
description: |
  Gift Packing Skill (Profile-24) with conditional item delegation
---

# Gift Packing Skill (Profile-24)

## Purpose
Pack gift boxes with items a, b, f under courier/gift_wrap conditions, delegating birthday and gift_wrap-specific inclusions to a shared logic.

## When to Use
Triggered by gift orders requiring conditional inclusions based on `birthday`, `gift_wrap`, `courier` attributes.

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `gift_wrap` (boolean), `courier` (boolean)
- Shelf availability of items a, b, f, c, e
- Task observation showing current box state and remaining calls

## Workflow
1. Pack items `a` (Tea), `b` (Cookies), and `f` (Extra cushioning pad) if `gift_wrap` is true and `courier` is true.
2. [reuse skill: conditional-inclusion-birthday-ribbon | when: `birthday` or `gift_wrap` attributes present | provides: conditional inclusion of `c` and `e`]
3. Seal the box after packing exactly one unit of each required item.

## Verification
- Confirm items `a`, `b`, `f` are present when `gift_wrap` and `courier` are both true.
- Verify `c` is present when `birthday` is true (via reused logic).
- Confirm `e` is present when `gift_wrap` is true (via reused logic).
- Ensure no extraneous items are included beyond required conditions.

## Constraints / Guardrails
- Only applies to items a, b, f, c, e.
- Does not handle `first_order` or `member` attributes.
- Assumes shelf availability of required items.
- Requires explicit sealing after all conditions are met.

## Output
Exactly one unit of required items (a, b, f, c, e as applicable) with no extraneous items, sealed box.
