# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Mandatory & Conditional Items
- **a (Tea)**: Required if `gift_wrap` is true or `first_order` is true.
- **b (Cookies)**: Required if `gift_wrap` is true or `first_order` is true.
- **c (Birthday card)**: Required only when both `birthday` and `gift_wrap` are true.
- **d (Tasting sample)**: Required when `first_order` and `gift_wrap` are both true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **x (Brand sticker)**: Required if `member` and `gift_wrap` are both true.
- **y (Coaster)**: Required only when `first_order` and `gift_wrap` are both true.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Verify attributes: `first_order`, `gift_wrap`, `birthday`, `courier`, and `member` from the order slip.
2. Pack items based on:
   - a/b if `gift_wrap` or `first_order` is true
   - c if `birthday` and `gift_wrap` are true
   - d if `first_order` and `gift_wrap` are true
   - e if `gift_wrap` is true
   - f if `courier` is true
   - x if `member` and `gift_wrap` are true
   - y if `first_order` and `gift_wrap` are true
3. Seal only when the box contains exactly the required items and no extras. For courier-specific rules, see [references/courier-protection.md](references/courier-protection.md).


## File references/courier-protection.md

## Courier Delivery Protection
When `courier` is true, include **f (Extra cushioning pad)** to protect fragile items. This is a fixed policy for all courier orders, regardless of other attributes.

