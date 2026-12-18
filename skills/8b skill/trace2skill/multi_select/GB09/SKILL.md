---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Mandatory items
- **a (Tea)**: Required when `member` is true or `first_order` is true.
- **b (Cookies)**: Required when `member` is true or `first_order` is true.
- **d (Tasting sample)**: Required only when `first_order` is true and `gift_wrap` is false.
- **f (Extra cushioning pad)**: Required when `courier` is true or `gift_wrap` is true.
- **x (Brand sticker)**: Never included in gift wrapping.

### Conditional requirements
- **c (Birthday card)**: Required when `birthday` is true, regardless of other attributes.
- **e (Decorative ribbon)**: Required only if `gift_wrap` is true and `birthday` is true.
- **y (Coaster)**: Required if `first_order` is true (member status irrelevant).

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check `gift_wrap` first: if true, exclude d (tasting sample) and include e (ribbon) only if `birthday` is also true.
2. Include a (tea) and b (cookies) if `member` is true or `first_order` is true.
3. Add c (birthday card) if `birthday` is true.
4. Include f (cushioning pad) if `courier` or `gift_wrap` is true.
5. Add y (coaster) if `first_order` is true.
6. Seal only when the box contains exactly the required quantities with no extra items.
