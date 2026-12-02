---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### a (Tea)
Always required regardless of order attributes.

### b (Cookies)
Always required regardless of order attributes.

### c (Birthday card)
Required only when birthday occasion is marked Yes.

### d (Tasting sample)
Required when gift wrapping is requested (gift_wrap = Yes).

### e (Decorative ribbon)
Required when gift wrapping is requested (gift_wrap = Yes).

### f (Extra cushioning pad)
Required when gift wrapping is requested (gift_wrap = Yes).

### x (Brand sticker)
Never required under any conditions.

### y (Coaster)
Always required regardless of order attributes.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, gift_wrap, courier, first_order)
2. Pack items based on explicit rules in 'Item inclusion rules'
3. Ensure exactly one unit of each required item
4. Seal box only when box contains exactly one unit of every required item
