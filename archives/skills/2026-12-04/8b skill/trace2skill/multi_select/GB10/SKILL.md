# Complete skill directory

## File SKILL.md

---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Shelf item conditions
- **a (Tea)**: Required when `first_order` and `gift_wrap` are both true
- **b (Cookies)**: Required when `gift_wrap` is true
- **c (Birthday card)**: Required when `birthday` is true
- **d (Tasting sample)**: Required when `courier` is true
- **e (Decorative ribbon)**: Required when `gift_wrap` is true
- **f (Extra cushioning pad)**: Required when `gift_wrap` or `courier` is true
- **x (Brand sticker)**: Required when `gift_wrap` is true
- **y (Coaster)**: Required when `gift_wrap` is true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check `birthday`, `gift_wrap`, `first_order`, and `courier` attributes
2. Add required items based on the rules above
3. Pack items in any order
4. Seal the box only when it contains exactly the required items and no extras

- [applicability-evidence](references/applicability-evidence.md)


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed conditions for item inclusion based on order attributes.
---
### Gift Wrapping
- `gift_wrap` requires e, f, x, y
- `gift_wrap` + `first_order` requires a, b, d
- `gift_wrap` + `courier` requires a, b, f
### Birthday
- `birthday` requires c
### Courier
- `courier` requires d, f
### Exclusions
- No items are excluded under observed conditions

