---
name: multi-select-gb01-r20
description: |
  Gift Packing Skill for Profile-20 with conditional item inclusion delegation
---

# Gift Packing Skill for Profile-20

## Applicability Rules
- **a (Tea)**: Required when `first_order` is true (confirmed in R20).
- **b (Cookies)**: Required when `first_order` is true (confirmed in R20).
- **c (Birthday card)**: [reuse skill: conditional-item-inclusion | when: `birthday` is true | provides: birthday card inclusion]
- **e (Decorative ribbon)**: [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: decorative ribbon inclusion]
- **f (Extra cushioning pad)**: [reuse skill: conditional-item-inclusion | when: `courier` is true | provides: cushioning pad inclusion]
- **d (Tasting sample)**: Unresolved; no evidence confirms or denies its inclusion.
- **x (Brand sticker)**: Unresolved; no evidence confirms or denies its inclusion.
- **y (Coaster)**: Unresolved; no evidence confirms or denies its inclusion.

## Packing & Sealing Procedure
1. **Pack `a`** if `first_order` is true.
2. **Pack `b`** if `first_order` is true.
3. [reuse skill: conditional-item-inclusion | when: `birthday` is true | provides: birthday card inclusion]
4. [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: decorative ribbon inclusion]
5. [reuse skill: conditional-item-inclusion | when: `courier` is true | provides: cushioning pad inclusion]
6. **Seal** only after confirming the box contains exactly the required items (no extras, no omissions).

## Unresolved Uncertainty
- **Items d, x, y**: No historical data confirms their inclusion or exclusion under any attribute combination. Their inclusion may depend on untested rules or external factors not captured in the provided records.
- **Courier dependency for `f`**: While `f` was included in R20 with `courier` true, this could be coincidental. Further testing is required to confirm if `courier` is a valid inclusion condition for `f`.

## Cited Evidence
- **R20**: Task success achieved with `a`, `b`, and `f` in the box. `e` and `c` were omitted, aligning with `gift_wrap` false and `birthday` false. No evidence supports inclusion of `d`, `x`, or `y`.
