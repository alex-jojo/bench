---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Core Inclusion Rules
- **Tea (a)**: Always included when `gift_wrap` is true; also included for first-time customers (`first_order`: true) when `gift_wrap` is true.
- **Cookies (b)**: Included when `gift_wrap` is true and `first_order` is true.
- **Birthday card (c)**: Required exclusively when `birthday` is true.
- **Tasting sample (d)**: Required for courier deliveries (`courier`: true).
- **Decorative ribbon (e)**: Required when `gift_wrap` is true and `courier` is true.
- **Extra cushioning pad (f)**: Required when `gift_wrap` is true and `courier` is false.
- **Brand sticker (x)**: Never included.
- **Coaster (y)**: Required only if `gift_wrap` and `birthday` are both true.

## Procedure

1. Check `birthday`, `gift_wrap`, `courier`, and `first_order` attributes.
2. Include:
   - **c (Birthday card)** if `birthday` is true.
   - **a (Tea)** and **b (Cookies)** if `gift_wrap` is true and `first_order` is true.
   - **d (Tasting sample)** if `courier` is true.
   - **e (Decorative ribbon)** if `gift_wrap` and `courier` are both true.
   - **f (Extra cushioning pad)** if `gift_wrap` is true and `courier` is false.
3. Exclude **x (Brand sticker)** and **y (Coaster)** if `courier` is false.
4. Pack items in any order, ensuring exactly one unit of each required item.
5. Seal the box only when the final contents match the required items.
