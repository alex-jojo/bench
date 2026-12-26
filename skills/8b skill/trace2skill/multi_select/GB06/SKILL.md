---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Shelf item conditions
- **a (Tea)**: Always included (unconditional)
- **b (Cookies)**: Included if `member` is true
- **c (Birthday card)**: Included if `birthday` is true
- **d (Tasting sample)**: Included if `gift_wrap` is true
- **e (Decorative ribbon)**: Included if `gift_wrap` or `birthday` is true
- **f (Extra cushioning pad)**: Included if `courier` is true
- **y (Coaster)**: Never included

When both `birthday` and `gift_wrap` are true, include e (decorative ribbon) and c (birthday card). When `member`, `first_order`, and `courier` are all true, include a (tea), b (cookies), and d (tasting sample).

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`.
2. Apply inclusion rules based on the above conditions.
3. Pack required items using `pack(item)`.
4. Seal the box with `seal()` only when all required items are included and no extras exist.
