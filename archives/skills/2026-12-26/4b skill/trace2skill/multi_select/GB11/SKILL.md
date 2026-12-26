---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

Items are included based on specific order attributes:
- **a (Tea)**: Always required
- **b (Cookies)**: Always required
- **c (Birthday card)**: Required when `birthday` is true
- **d (Tasting sample)**: Always required
- **e (Decorative ribbon)**: Required when `birthday` is true
- **f (Extra cushioning pad)**: Required when `courier` is true
- **x (Brand sticker)**: Required when `member` is true and `courier` is false
- **y (Coaster)**: Required if `gift_wrap` is false or `courier` is false

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check delivery method first: if `courier` is true, pack a (Tea), b (Cookies), and f (Extra cushioning pad).
2. Verify `birthday` attribute: if true, add c (Birthday card).
3. Check `gift_wrap` attribute: if true, add e (Decorative ribbon) and x (Brand sticker).
4. Check `first_order` attribute: if true, add y (Coaster).
5. Seal the box only when it contains exactly one unit of each required item.
