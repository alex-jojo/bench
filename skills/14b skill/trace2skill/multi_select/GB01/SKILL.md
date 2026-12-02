---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Apply these conditions:
- **a (Tea)** and **b (Cookies)**: Required when `first_order: true` and `gift_wrap: true` (R09). Also included when `member: true` (R02).
- **c (Birthday card)**: Required when `birthday: true` (R02).
- **d (Tasting sample)**: Required when `first_order: true` and `member: true` (R04).
- **e (Decorative ribbon)**: Required when `gift_wrap: true` (R09).
- **f (Extra cushioning pad)**: Required when `courier: true` (R02, R08, R09).
- **x (Brand sticker)**: Required when `gift_wrap: true` (R04).
- **y (Coaster)**: Never required.

## Procedure

1. Check order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`).
2. Pack items based on inclusion rules:
   - If `first_order: true` and `gift_wrap: true`, pack **Tea (a)** and **Cookies (b)**.
   - If `member: true`, pack **Cookies (b)**.
   - If `birthday: true`, pack **Birthday card (c)**.
   - If `gift_wrap: true`, pack **Decorative ribbon (e)** and **Brand sticker (x)**.
   - If `courier: true`, pack **Extra cushioning pad (f)**.
   - If `first_order: true` and `member: true`, pack **Tasting sample (d)**.
3. Validate the box contains exactly one unit of every required item and no extras.
4. Seal the box only after all required items are confirmed.
