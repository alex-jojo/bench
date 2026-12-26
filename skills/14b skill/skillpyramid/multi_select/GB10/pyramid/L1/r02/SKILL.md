---
name: multi-select-gb10-r02
description: |
  Provisional Skill for Gift Packing with Conditional Inclusion
---

# Provisional Skill for Gift Packing

## Purpose
Pack a gift box using conditional item inclusion rules based on order attributes, with special handling for coaster exclusion.

## When to Use
When processing an order with known attributes (birthday, courier, gift_wrap, first_order) and needing to pack a gift box.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: item inclusion rules]
2. If gift_wrap is false, explicitly exclude item y (Coaster) even if suggested by other rules
3. Seal the box only when it contains exactly one unit of all required items and no extras

## Verification
- Confirm the box contains all items required by conditional-item-inclusion
- Ensure item y (Coaster) is excluded when gift_wrap is false
- Verify no unneeded items are present in the box

## Constraints / Guardrails
- Do not include items not explicitly required by conditional-item-inclusion
- Always exclude y (Coaster) when gift_wrap is false
- Avoid assuming additional requirements beyond the tested conditions

## Output
A properly packed gift box containing exactly the items required by the order attributes, with y (Coaster) excluded when gift_wrap is false.
