---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

- **Item a (Tea):** Required if `gift_wrap` is true or `first_order` is true.
- **Item b (Cookies):** Required if `gift_wrap` is true or `first_order` is true.
- **Item c (Birthday card):** Required **only when** `birthday` is true.
- **Item d (Tasting sample):** Never required. Do not include under any conditions.
- **Item e (Decorative ribbon):** Required if `gift_wrap` is true.
- **Item f (Extra cushioning pad):** Required if `courier` is true, **but never** when `gift_wrap` and `member` are both true.
- **Item x (Brand sticker):** Required **only when** `member` is true.
- **Item y (Coaster):** Required **only when** `gift_wrap` and `member` are both true.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Verify all order attributes: `birthday`, `gift_wrap`, `courier`, `first_order`, and `member`
2. Apply inclusion rules based on the above attributes
3. When `gift_wrap` and `member` are both true, include 'y' (Coaster) **instead of** 'f' (Extra cushioning pad)
4. Pack items in any order
5. Seal only when the box contains exactly the required items (no extras, no omissions)
