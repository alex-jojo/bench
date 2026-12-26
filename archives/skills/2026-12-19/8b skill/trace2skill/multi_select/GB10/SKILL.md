---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Core Inclusion Rules
- **Tea (a)** and **Cookies (b)**: Always included in every order.
- **Birthday card (c)**: Required when `birthday` is true.
- **Tasting sample (d)**: Required when `first_order` is true and `gift_wrap` is false.
- **Decorative ribbon (e)**: Required when `gift_wrap` is true.
- **Extra cushioning pad (f)**: Required when `gift_wrap` or `courier` is true.
- **Brand sticker (x)** and **Coaster (y)**: Never included under any profile.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes: `birthday`, `gift_wrap`, `first_order`, `member`, and `courier`.
2. Always pack Tea (a) and Cookies (b) first.
3. Add:
   - Birthday card (c) if `birthday` is true
   - Tasting sample (d) if `first_order` is true and `gift_wrap` is false
   - Decorative ribbon (e) if `gift_wrap` is true
   - Extra cushioning pad (f) if `gift_wrap` or `courier` is true
4. Seal the box only when it contains exactly one unit of each required item and no others.
