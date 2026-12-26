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
- **a (Tea)**: Always required.
- **b (Cookies)**: Always required.
- **c (Birthday card)**: Required only if `birthday` is true.
- **d (Tasting sample)**: Required if `first_order` is true or `courier` is true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Never required.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes: `birthday`, `gift_wrap`, `first_order`, and `courier`.
2. Include tea (a) and cookies (b) unconditionally.
3. Add birthday card (c) if `birthday` is true.
4. Include tasting sample (d) if `first_order` or `courier` is true.
5. Add decorative ribbon (e) if `gift_wrap` is true.
6. Verify final box contains exactly one unit of each required item before sealing.

- [applicability-evidence](references/applicability-evidence.md)


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed conditions for item inclusion based on order attributes
---
## Evidence Summary
- Tea (a) and cookies (b) are always included (R04, R05).
- Birthday card (c) required when `birthday` = true (R04).
- Tasting sample (d) required for `first_order` = true or `courier` = true (R03, R05).
- Decorative ribbon (e) required when `gift_wrap` = true (R04).
- Extra cushioning pad (f), Brand sticker (x), and Coaster (y) are never required (R04).

## Verification
Always confirm final box contains exactly one unit of each required item before sealing.

