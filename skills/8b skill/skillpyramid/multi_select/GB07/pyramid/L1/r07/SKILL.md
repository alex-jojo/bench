---
name: multi-select-gb07-r07
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion
---

# Gift Box Packing Rules Based on Order Attributes

## Purpose
Enforces conditional item inclusion in gift boxes based on order attributes using reusable conditional logic.

## When to Use
- When packing gift boxes with conditional item requirements tied to order attributes like gift_wrap, courier, etc.

## Inputs / Expected Context
- Order attributes: birthday, member, first_order, gift_wrap, courier
- Shelf item IDs: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack e]
2. [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack f]
3. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack a]
4. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack b]
5. Call `seal()` only when the box contains exactly the required items (no extra or missing units).

## Verification
- Confirm items e, f, a, and b are present when gift_wrap and courier are true.
- Ensure no other items are included in the box.

## Constraints / Guardrails
- Only valid shelf items can be packed.
- Attributes must be one of the defined order attributes.
- This skill must be used in conjunction with conditional-item-inclusion to enforce conditional inclusion rules.

## Output
- A sealed gift box containing items e, f, a, and b when gift_wrap and courier are true, with no extraneous items.
