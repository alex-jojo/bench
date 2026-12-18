---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

- **a (Tea)**: Always required.
- **b (Cookies)**: Always required.
- **c (Birthday card)**: Required if `birthday: true` (Birthday occasion marked Yes).
- **d (Tasting sample)**: Required if `first_order: true`.
- **e (Decorative ribbon)**: Required if `gift_wrap: true`.
- **f (Extra cushioning pad)**: Required if `courier: true`.
- **x (Brand sticker)**: Required if `member: true` or `first_order: true`.
- **y (Coaster)**: Never required.

## Procedure

Read the order. **Verify attributes first**: Check `birthday`, `gift_wrap`, `courier`, `member`, and `first_order`. Pack required items based on their conditions: always include a and b; include c if `birthday: true`; include e if `gift_wrap: true`; include f if `courier: true`; include x if `member: true` or `first_order: true`. Exclude d and y under all circumstances. Ensure no unneeded items are added before sealing.
