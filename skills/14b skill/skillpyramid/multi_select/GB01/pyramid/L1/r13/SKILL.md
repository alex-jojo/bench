---
name: multi-select-gb01-r13
description: |
  Provisional Skill for Gift Box Packing with Conditional Item Inclusion
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack gift boxes based on order attributes while delegating conditional item inclusion to a reusable atomic skill.

## When to Use
This skill is used when packing gift boxes for orders with specific attributes like `first_order`, `gift_wrap`, or `courier`.

## Inputs / Expected Context
- Order attributes: `first_order`, `gift_wrap`, `courier`, `birthday` (boolean values)
- Shelf inventory for items a (Tea), b (Cookies), d (Tasting sample), x (Brand sticker), y (Coaster)
- Access to the `conditional-item-inclusion` skill for handling birthday, gift_wrap, and courier attributes

## Workflow
1. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** if `first_order` is true.  
2. [reuse skill: conditional-item-inclusion | when: `birthday`, `gift_wrap`, or `courier` is true | provides: conditional inclusion of c, e, f]  
3. **Do not pack x (Brand sticker)** under any conditions.  
4. Seal the box only when all required items are present and no unneeded items are included.

## Verification
- Confirm **a, b, d** are present if `first_order` is true.  
- Confirm **c, e, f** are included according to `conditional-item-inclusion`'s rules.  
- Ensure **x** is never included.  
- Validate that the box contains exactly one unit of each required item with no extraneous items.

## Constraints / Guardrails
- **x (Brand sticker)** is explicitly excluded.  
- **a, b, d** are only packed when `first_order` is true.  
- **c, e, f** are managed by the `conditional-item-inclusion` skill, ensuring correct inclusion based on order attributes.  
- Does not override other packing rules for items not governed by these attributes.

## Output
A gift box containing:
- **a, b, d** if `first_order` is true
- **c, e, f** as determined by `conditional-item-inclusion` based on `birthday`, `gift_wrap`, and `courier` attributes
- No **x** or other unneeded items
