---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

Use the following rules to determine item inclusion:

- **c (Birthday card)**: Include only when 'Birthday occasion' is true.
- **x (Brand sticker)**: Always included.
- **y (Coaster)**: Include when 'Courier delivery' is true.
- **e (Decorative ribbon)**: Include when 'Gift wrapping' is true.
- **f (Extra cushioning pad)**: Include when 'Courier delivery' is true.
- **a (Tea)**: Include when 'Member' is true.
- **b (Cookies)**: Include when 'First order' is true.
- **d (Tasting sample)**: Include when 'Courier delivery' is true.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, gift_wrap, courier, first_order, member)
2. Pack a and b unconditionally if gift_wrap and courier are true
3. Pack c if birthday is true
4. Pack e if gift_wrap is true
5. Pack f if courier is true
6. Pack d if courier is true
7. Pack x always
8. Seal only when box contains exactly one unit of each required item and no extras
9. The first successful pack of each required item earns a reward.
