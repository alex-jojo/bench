---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Shelf item conditions
- **a (Tea)**: Required if `first_order: true` and `gift_wrap: false`
- **b (Cookies)**: Required if `first_order: true` or `member: true`, but excluded if `gift_wrap: true`
- **c (Birthday card)**: Required only when both `birthday: true` and `gift_wrap: true`
- **d (Tasting sample)**: Required only when `courier: true` and `birthday: false`
- **e (Decorative ribbon)**: Required if `gift_wrap: true`
- **f (Extra cushioning pad)**: Required if `gift_wrap: true` or `courier: true`
- **x (Brand sticker)**: Never included
- **y (Coaster)**: Required only when `courier: true`

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.
