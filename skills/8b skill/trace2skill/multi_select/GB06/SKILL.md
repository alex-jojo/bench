# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Shelf Item Conditions
- **a (Tea)**: Required when `member` is true and `first_order` is false, or when `gift_wrap` is true.
- **b (Cookies)**: Required when `member` is true and `first_order` is false, or when `gift_wrap` is true.
- **c (Birthday card)**: Always included when `birthday` is true, regardless of other attributes.
- **d (Tasting sample)**: Required when `first_order` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true or `courier` is true.
- **x (Brand sticker)**: Required if `member` is true.
- **y (Coaster)**: Required when `gift_wrap` is true.

**Warning**: Only include items explicitly listed in these conditions. Do not add unlisted items under any profile.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check `birthday` attribute first: add **c (Birthday card)** if true.
2. Verify `member` and `first_order` status: add **a (Tea)** and **b (Cookies)** if `member` is true and `first_order` is false.
3. Evaluate `gift_wrap`: add **e (Decorative ribbon)**, **f (Extra cushioning pad)**, and **y (Coaster)** if true.
4. Seal only when all required items are packed exactly once.

➔ [Read applicability rules](references/applicability-evidence.md) for detailed conditions


## File references/applicability-evidence.md

## Applicability Evidence

### Birthday-Driven Inclusions
- **c (Birthday card)**: Always included when `birthday` is true (success: R19).

### Member/Order History
- **a (Tea)** and **b (Cookies)**: Required for members who are not first-time buyers (success: R14).

### Gift Wrap Dependencies
- **e (Decorative ribbon)**, **f (Extra cushioning pad)**, and **y (Coaster)**: Always included when `gift_wrap` is true (success: R09, R20).
- **d (Tasting sample)**: Required for first-time orders (success: R14).
- **c (Birthday card)**: Not excluded by `gift_wrap` status (success: R19).

