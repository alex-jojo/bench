---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Item inclusion rules

- **a (Tea)**: Always required
- **b (Cookies)**: Always required
- **c (Birthday card)**: Required if birthday is true
- **d (Tasting sample)**: Required if courier is true
- **e (Decorative ribbon)**: Required if gift_wrap is true
- **f (Extra cushioning pad)**: Required if courier is true
- **x (Brand sticker)**: Required if gift_wrap is true
- **y (Coaster)**: Required if gift_wrap is true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, courier, gift_wrap)
2. Pack items based on inclusion rules
3. Seal the box only when it contains exactly one unit of every required item and no others.
