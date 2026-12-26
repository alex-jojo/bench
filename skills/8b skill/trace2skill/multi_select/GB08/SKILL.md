---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Required items based on order attributes
- **a (Tea)**: Required when `first_order` is true or `gift_wrap` is true
- **b (Cookies)**: Required when `first_order` is true or `gift_wrap` is true
- **c (Birthday card)**: Required only when `birthday` and `gift_wrap` are both true
- **d (Tasting sample)**: Required when `member` is true and `gift_wrap` is false
- **e (Decorative ribbon)**: Required when `gift_wrap` is true
- **f (Extra cushioning pad)**: Required when `courier` is true
- **x (Brand sticker)**: Required when `courier` is true
- **y (Coaster)**: Required when `gift_wrap` is true

## Procedure

1. Check `birthday`, `first_order`, `courier`, `gift_wrap`, and `member` attributes on the order slip.
2. Include required items based on the following conditions:
   - If `first_order` is true, include **a (Tea)** and **b (Cookies)**.
   - If `birthday` and `gift_wrap` are both true, include **c (Birthday card)**.
   - If `courier` is true, include **f (Extra cushioning pad)**, **x (Brand sticker)**, and **y (Coaster)**.
   - If `gift_wrap` is true, include **e (Decorative ribbon)**.
   - If `member` is true and `gift_wrap` is false, include **d (Tasting sample)**.
3. Pack items in any order using `pack(item)` for each required shelf ID.
4. Call `seal()` only when the box contains exactly the required quantities and no extra items.
