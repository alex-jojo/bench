---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Item inclusion rules

- **Birthday card (c)**: Include if 'Birthday occasion' is marked Yes (birthday = true)
- **Tea (a)**: Include if member is true or first_order is true
- **Cookies (b)**: Include if first_order is true
- **Tasting sample (d)**: Not required unless specified in the order
- **Cushioning pad (f)**: Include if courier is true
- **Decorative ribbon (e)**: Include if gift_wrap is true
- **Brand sticker (x)**: Include if member is true
- **Coaster (y)**: Include if gift_wrap is true

Check these conditions against the order profile before packing.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Verify the order profile (member, first_order, gift_wrap, courier, birthday)
2. Pack items based on the inclusion rules above
3. Ensure no extra items are added when not required
4. Seal the box only when it contains exactly one unit of every required item and no others
