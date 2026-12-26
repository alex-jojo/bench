---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

## Item inclusion rules

Use the recorded evidence for this store:

- **a (Tea)** and **b (Cookies)**: Always required unless explicitly excluded by order attributes (not observed in this dataset).
- **c (Birthday card)**: Required when `birthday` is true. Exception: Excluded when `birthday=true`, `first_order=true`, and `gift_wrap=true` (R18).
- **d (Tasting sample)**: Required when `birthday=true` and `gift_wrap=true` (R06).
- **e (Decorative ribbon)**: Required when `gift_wrap=true` (R17). Excluded when `gift_wrap=false` (R17).
- **f (Extra cushioning pad)**: Required when `courier=true` (R02, R19, R20).
- **x (Brand sticker)**: Required when `member=true` and `first_order=false` (Patch 1).
- **y (Coaster)**: Required when `gift_wrap=true` and `courier=false` (Patch 1).

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.


1. Check the order slip for all attributes (birthday, gift_wrap, courier, member, first_order).
2. Verify each item against the inclusion rules in "Item inclusion rules" (e.g., ensure `birthday=true` for c, `gift_wrap=true` for e, etc.).
3. Pack each required item exactly once, ensuring no over-inclusions.
4. Seal the box only when all required items are present with no extras. Sealing earns no points but is required for task completion.
