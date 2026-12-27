---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### a (Tea)
- Always required

### b (Cookies)
- Always required

### c (Birthday card)
- Required only if birthday: true

### d (Tasting sample)
- Required only if gift_wrap: true or courier: true

### e (Decorative ribbon)
- Required only if gift_wrap: true or courier: true

### f (Extra cushioning pad)
- Always required

### x (Brand sticker)
- Required only if gift_wrap: true

### y (Coaster)
- Required only if gift_wrap: true or courier: true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check 'birthday' attribute: if true, pack 'c' and 'e'.
2. Check 'gift_wrap' attribute: if true, pack 'e' for wrapping and 'a', 'f'.
3. Check 'member' attribute: if true, pack 'x' if first_order is true.
4. Check 'courier' attribute: if false and first_order is true, exclude 'x'.
5. Seal when box contains exactly required items and no extras.
