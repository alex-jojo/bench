---
name: multi-select-gb07-r09
description: |
  Gift Box Packing Policy (Provisional) with conditional item inclusion reuse
---

# Gift Box Packing Policy (Provisional)

## Purpose
Applies conditional item inclusion rules to pack gift boxes based on order attributes.

## When to Use
- When packing gift boxes with conditional item requirements based on order attributes.

## Inputs / Expected Context
- Order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, `courier`
- Shelf item IDs: "a" (Tea), "b" (Cookies), "c" (Birthday card), "d" (Tasting sample), "e" (Decorative ribbon), "f" (Extra cushioning pad), "x" (Brand sticker), "y" (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack a]
2. [reuse skill: conditional-item-inclusion | when: member is true | provides: pack b]
3. [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack f]
4. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: pack c]
5. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack e]
6. [reuse skill: conditional-item-inclusion | when: member is true | provides: pack x]
7. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack y]
8. Seal only when the box contains exactly the required items (no extras, no omissions).

## Verification
- Confirm the box contains exactly the items specified by active conditions.
- Ensure no unneeded items are included.

## Constraints / Guardrails
- Only valid shelf items can be packed.
- Attributes must be one of the defined order attributes.
- Items with unresolved conditions (e.g., "d", "x", "y") are not automatically included.

## Output
- A sealed box containing exactly the items required by active order attributes.
