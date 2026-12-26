---
name: multi-select-gb10-r13
description: |
  Skill: Gift Box Packing Policy (Profile-15) with conditional item inclusion
---

# Gift Box Packing Policy (Profile-15)

## Purpose
Pack a gift box according to conditional item inclusion rules derived from order attributes, using a reusable policy for item selection.

## When to Use
When processing an order with attributes like birthday, courier, gift_wrap, or first_order that require conditional item inclusion.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: list of required items]
2. Use `pack(item)` for each item returned by the conditional-item-inclusion skill.
3. Call `seal()` only when the box contains exactly one unit of every required item and no others.

## Verification
- Confirm that the box contains exactly one unit of each item required by the conditional-item-inclusion policy.
- Ensure no unneeded items are present in the box.

## Constraints / Guardrails
- Do not include items not explicitly required by the conditional-item-inclusion policy.
- Do not assume additional requirements beyond the tested conditions.
- Avoid including items like `d`, `x`, or `y` unless explicitly required by other attributes (not currently observed).

## Output
A sealed gift box containing exactly one unit of each item required by the conditional-item-inclusion policy based on the current order's attributes.
