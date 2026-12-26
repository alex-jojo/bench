---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Shelf Item Conditions
- **a (Tea)**: Always required
- **b (Cookies)**: Required if `first_order: true`
- **c (Birthday card)**: Required only if `birthday: true` **and** `gift_wrap: true`
- **d (Tasting sample)**: Required if `gift_wrap: true`
- **e (Decorative ribbon)**: Required if `gift_wrap: true`
- **f (Extra cushioning pad)**: Required if `courier: true` **and** `gift_wrap: true`
- **x (Brand sticker)**: Always required
- **y (Coaster)**: Excluded when `courier: true`; included otherwise

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Verify `first_order`, `birthday`, `gift_wrap`, and `courier` status
2. Apply inclusion rules in this priority order: first_order → gift_wrap → birthday
3. Pack required items in any order, ensuring no extra units or unneeded items are added
4. Seal only when the box contains exactly one unit of every required item and no other items
