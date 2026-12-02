---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Item Inclusion Rules

- **a (Tea)**: Always include
- **b (Cookies)**: Always include
- **c (Birthday card)**: Include if `birthday` is true
- **d (Tasting sample)**: Include if `courier` is true
- **e (Decorative ribbon)**: Always include
- **f (Extra cushioning pad)**: Include if `member` and `first_order` is false
- **x (Brand sticker)**: Include if `member` and `courier` are true
- **y (Coaster)**: Never include under any conditions

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (`birthday`, `gift_wrap`, `first_order`, `member`, `courier`).
2. Pack items based on the inclusion rules above.
3. Seal the box only when it contains exactly one unit of every required item and no others.
