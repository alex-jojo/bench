---
name: multi-select-gb10-r11
description: |
  Gift Box Packing Skill with Gift Wrap Reuse
---

# Gift Box Packing Skill

## Applicability Rules
- **c (Birthday card)**: Required if `birthday` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **a (Tea)**: Required if `first_order` is true.
- **b (Cookies)**: Required if `first_order` is true.
- **d (Tasting sample)**: Untested possibility; not ruled out.
- **e (Decorative ribbon)**: No evidence; may depend on `gift_wrap`.
- **x (Brand sticker)**: No evidence; may depend on `member`.
- **y (Coaster)**: No evidence; may depend on `gift_wrap`.

## Packing & Sealing Procedure
1. [reuse skill: pack-a-b-f-for-gift-wrap | when: gift_wrap is true | provides: packing a, b, f]
2. Pack **a** if `first_order` is true and `gift_wrap` is false.
3. Pack **b** if `first_order` is true and `gift_wrap` is false.
4. Pack **c** if `birthday` is true.
5. Pack **f** if `courier` is true and `gift_wrap` is false.
6. Avoid packing **d**, **e**, **x**, **y** unless additional attributes (e.g., `gift_wrap`) are true.

## Unresolved Uncertainty
- **d (Tasting sample)**: May or may not be required in cases where `gift_wrap` is false.
- **e**, **x**, **y**: Dependency on unspecified attributes (e.g., `gift_wrap`, `member`) remains untested.
