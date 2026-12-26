---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Required items
- **a (Tea)**: Always required.
- **b (Cookies)**: Always required.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Excluded when `gift_wrap` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true **and** `courier` is true.
- **x (Brand sticker)**: Required when `gift_wrap` is true.
- **y (Coaster)**: Required when `gift_wrap` is true.

## Procedure

1. **Check order attributes**: Verify `birthday`, `gift_wrap`, `courier`, `member`, and `first_order`.
2. **Apply inclusion rules**:
   - Always include **Tea (a)** and **Cookies (b)**.
   - Include **Birthday card (c)** if `birthday` is true.
   - Exclude **Tasting sample (d)** if `gift_wrap` is true.
   - Include **Decorative ribbon (e)**, **Brand sticker (x)**, and **Coaster (y)** if `gift_wrap` is true.
   - Include **Extra cushioning pad (f)** if both `courier` and `gift_wrap` are true.
3. **Pack selected items** using `pack(item)` for each required item.
4. **Seal the box** with `seal()` once all required items are included and no extras exist.
