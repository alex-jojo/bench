---
name: multi-select-gb08-r18
description: |
  Packs gift items based on order attributes and delivery method.
---

# Gift Packing Skill for Profile-13

## Applicability
- **a (Tea)**: Required when `first_order` is true and `gift_wrap` is true.
- **b (Cookies)**: Required when `first_order` is true and `gift_wrap` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **c (Birthday card)**: Uncertain; not included in this profile's successful box despite `birthday` being true.
- **d (Tasting sample)**: Never required.
- **f (Extra cushioning pad)**: Required when `courier` is true.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **[reuse skill: pack-courier-items | when: courier is true | provides: a, b, f]**
2. If courier is false, pack `a`, `b`, and `e` based on `first_order` and `gift_wrap` attributes.
3. **Seal** the box after confirming it contains exactly one unit of each required item.

## Unresolved Uncertainty
- The `birthday` attribute (true) does not mandate inclusion of `c` (Birthday card) when `gift_wrap` is true. This may depend on additional unobserved factors or conflicting policies not captured in this trajectory.

## Evidence
- **R18**: Successful box contains `a`, `b`, and `e` under `birthday: true`, `gift_wrap: true`, and `first_order: true`. No `c` or other items are included, suggesting `c` may be conditional on `gift_wrap: false` or other attributes.
