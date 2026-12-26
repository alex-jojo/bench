---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Required items
- **a (Tea)**: Include if `first_order` is true
- **b (Cookies)**: Include if `first_order` is true
- **c (Birthday card)**: Include if `birthday` is true
- **d (Tasting sample)**: Not required by observed policy
- **e (Decorative ribbon)**: Include if `gift_wrap` is true
- **f (Extra cushioning pad)**: Include if `first_order` or `courier` is true
- **x (Brand sticker)**: Include if `member` is true
- **y (Coaster)**: Include if `member` is true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check `first_order`, `birthday`, `gift_wrap`, `courier`, and `member` attributes.
2. Pack `a` and `b` if `first_order` is true.
3. Pack `c` if `birthday` is true.
4. Pack `f` if `first_order` or `courier` is true.
5. Pack `e` if `gift_wrap` is true.
6. Pack `x` and `y` if `member` is true.
7. Seal the box only when it contains exactly one unit of each required item.
