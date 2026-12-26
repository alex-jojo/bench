---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Core items
- **Tea (a)** and **Cookies (b)**: Required when `gift_wrap` is true.

### Gift wrapping requirements
- **Decorative ribbon (e)**, **Tasting sample (d)**, **Brand sticker (x)**, and **Coaster (y)**: Required when `gift_wrap` is true. **Tasting sample (d)** is excluded if `gift_wrap` is true.
- **Birthday card (c)**: Required only if both `birthday` and `gift_wrap` attributes are true.

### Courier delivery
- **Extra cushioning pad (f)**: Required when `courier` is true.
- **Brand sticker (x)**: Always included in all orders.

### Special cases
- **Tasting sample (d)**: Required if `first_order` is true and `gift_wrap` is false.
- **Coaster (y)**: Required when `gift_wrap` is true.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Verify `gift_wrap`, `birthday`, `courier`, `first_order`, and `member` attributes.
2. Include tea (a) and cookies (b) if `gift_wrap` is true.
3. Add decorative ribbon (e), tasting sample (d), brand sticker (x), and coaster (y) if `gift_wrap` is true. Exclude tasting sample (d) if `gift_wrap` is true.
4. Include birthday card (c) only if both `birthday` and `gift_wrap` are true.
5. Add extra cushioning pad (f) for courier deliveries.
6. Include tasting sample (d) if `first_order` is true and `gift_wrap` is false.
7. Always include brand sticker (x).
8. Seal the box only when it contains exactly the required items with no extras.
