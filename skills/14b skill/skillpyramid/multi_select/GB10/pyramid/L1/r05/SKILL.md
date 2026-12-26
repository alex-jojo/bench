---
name: multi-select-gb10-r05
description: |
  Skill: Gift Box Packing for Profile-03 with conditional inclusion
---

# Gift Box Packing for Profile-03

## Purpose
Pack a gift box for Profile-03 using conditional item inclusion rules based on order attributes.

## When to Use
When processing an order for Profile-03 that requires conditional item inclusion based on attributes like birthday, courier, gift_wrap, or first_order.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: list of required items]
2. Pack each item in the list returned by the conditional-item-inclusion skill.
3. Seal the box once all required items are packed.

## Verification
- Confirm that the box contains exactly one unit of each item required by the current order attributes (as determined by conditional-item-inclusion)
- Ensure no unneeded items are present in the box

## Constraints / Guardrails
- Do not include items not explicitly required by the conditional-item-inclusion skill
- Follow the output list from conditional-item-inclusion strictly
- Avoid assumptions about item inclusion beyond the tested conditions

## Output
A sealed gift box containing only the items required by the current order attributes, as determined by the conditional-item-inclusion skill.
