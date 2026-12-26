---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

Use the following conditions to determine which shelf items to include:

- **a (Tea)**: Include if 'birthday' is true.
- **b (Cookies)**: Include if 'birthday' is true.
- **c (Birthday card)**: Include if 'birthday' is true.
- **d (Tasting sample)**: Include if 'first_order' is true.
- **e (Decorative ribbon)**: Include if 'birthday' is true or 'gift_wrap' is true.
- **f (Extra cushioning pad)**: Include if 'courier' is true.
- **x (Brand sticker)**: Include if 'member' is true.
- **y (Coaster)**: Include if 'gift_wrap' is true.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes: birthday, gift_wrap, member, first_order, courier.
2. Apply item inclusion rules based on attribute combinations.
3. Pack required items using `pack(item)`.
4. Seal the box with `seal()` only when all required items are packed exactly once.
5. Verify box contents before sealing to maximize reward points.
