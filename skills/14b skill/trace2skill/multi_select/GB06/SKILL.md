---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Based on observed evidence:
- **a (Tea)**: Always required regardless of order attributes (Patch 2).
- **b (Cookies)**: Always required regardless of order attributes (Patch 2).
- **c (Birthday card)**: Required only when `birthday` is true (Patches 1, 2, 4).
- **d (Tasting sample)**: Required when `first_order` is true (Patches 1, 3, 4).
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (Patch 2) or `first_order` is true (Patch 1). Exclude if `gift_wrap` is false (Patch 1).
- **f (Extra cushioning pad)**: Required when `courier` is true (Patches 1, 2, 5).
- **x (Brand sticker)**: Excluded if `gift_wrap` is false (Patch 1).
- **y (Coaster)**: No recorded conditions.

Use the recorded evidence for this store.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

### Validation Steps
1. Verify `birthday`, `first_order`, `member`, `gift_wrap`, and `courier` values from the order slip.
2. Cross-check each shelf item against the inclusion rules above.
3. Pack only items explicitly required by the order attributes. Reject any item not meeting its condition.
4. For courier deliveries, explicitly pack item `f` (Extra cushioning pad) even if not listed in the order slip (Patch 2).
5. Confirm no unneeded items (like x when `gift_wrap` is false) are included before sealing (Patch 1).
6. Ensure items **a (Tea)** and **b (Cookies)** are included in all orders (Patch 2).
7. Validate overlapping conditions (e.g., first_order+birthday+gift_wrap+courier) to ensure all applicable rules are followed (Patch 3).
