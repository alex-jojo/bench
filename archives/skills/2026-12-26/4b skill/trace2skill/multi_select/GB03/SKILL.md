---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Required items
- **a (Tea)**: Include when 'birthday' is true
- **b (Cookies)**: Include when 'birthday' is true
- **c (Birthday card)**: Include when 'birthday' is true
- **d (Tasting sample)**: Include when 'first_order' is true
- **e (Decorative ribbon)**: Include when 'gift_wrap' is true or 'courier' is true
- **f (Extra cushioning pad)**: Include when 'courier' is true or 'first_order' is true
- **x (Brand sticker)**: Include when 'member' is true
- **y (Coaster)**: Include when 'courier' is true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

Check if 'Birthday occasion' is true and include the birthday card if so. Check if 'Gift wrapping' is true and include the ribbon if so. Check if 'courier' is true and include the ribbon, coaster, and cushioning pad if so. Check if 'first_order' is true and include the tasting sample and cushioning pad if so. Check if 'member' is true and include the brand sticker if so. Only seal when the box contains exactly one unit of every required item.
