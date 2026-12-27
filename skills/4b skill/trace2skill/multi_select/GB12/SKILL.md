---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### a (Tea)
- Required when member is true or birthday and gift_wrap are both true.

### b (Cookies)
- Required when member is true or birthday and gift_wrap are both true.

### c (Birthday card)
- Required when birthday is true and gift_wrap is true.
- Required when birthday is true and courier is false.

### d (Tasting sample)
- Required when member is true or birthday and gift_wrap are both true.

### e (Decorative ribbon)
- Required when gift_wrap is true.
- Required when birthday and gift_wrap are both true.

### f (Extra cushioning pad)
- Required when gift_wrap is true or birthday and first_order are both true.

### x (Brand sticker)
- Required when member is true.

### y (Coaster)
- Required when courier is true.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, member, first_order, gift_wrap, courier)
2. Apply item inclusion rules from the "Item inclusion rules" section
3. Pack required items using pack(item)
4. Seal the box only when it contains exactly one unit of every required item and no others.
