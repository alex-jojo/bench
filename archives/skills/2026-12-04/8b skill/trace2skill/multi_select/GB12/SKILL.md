---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Mandatory Items
- **a (Tea)** and **b (Cookies)** are always included in every order.

### Gift Wrapping Essentials
- **d (Tasting sample)**, **e (Decorative ribbon)**, and **f (Extra cushioning pad)** are required when `gift_wrap` is true.

### Conditional Items
- **c (Birthday card)** is required only when both `birthday` and `gift_wrap` are true.

### Non-Required Items
- **x (Brand sticker)** and **y (Coaster)** are never included based on all observed success cases.

## Procedure

1. Check order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`.
2. Include:
   - Always: a (Tea), b (Cookies)
   - When `gift_wrap`=true: d, e, f
   - When `birthday`=true and `gift_wrap`=true: c
3. Pack items in any order, ensuring no extras.
4. Seal only when the box contains exactly the required items.
