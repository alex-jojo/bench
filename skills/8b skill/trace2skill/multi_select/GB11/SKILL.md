---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Mandatory items
- **Tea (a)** and **Cookies (b)** are always included regardless of order attributes.

### Conditional items
- **Extra cushioning pad (f)** is required when `courier: true`.
- **Birthday card (c)** is required when `birthday: true`.
- **Decorative ribbon (e)** is required when `gift_wrap: true`.
- **Tasting sample (d)** is required when `first_order: true`.
- **Brand sticker (x)** is required when `member: true`.
- **Coaster (y)** is required when `courier: true`.

## Procedure

1. Verify `birthday`, `gift_wrap`, `courier`, `member`, and `first_order` attributes from the order slip.
2. Pack **Tea (a)** and **Cookies (b)** first as mandatory items.
3. Add **Extra cushioning pad (f)** if `courier: true`.
4. Include **Birthday card (c)** if `birthday: true`.
5. Add **Decorative ribbon (e)** if `gift_wrap: true`.
6. Add **Tasting sample (d)** if `first_order: true`.
7. Add **Brand sticker (x)** if `member: true`.
8. Add **Coaster (y)** if `courier: true`.
9. Seal the box only when it contains exactly the required items with no extras.
