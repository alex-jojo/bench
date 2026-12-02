---
name: multi-select-gb09-r03
description: |
  Gift Box Packing Skill (Profile-25)
---

# Gift Box Packing Skill (Profile-25)

## Applicability Rules
- **a (Tea)**: Required when `gift_wrap` is true. Observed in R03 with `gift_wrap: true`.
- **b (Cookies)**: Required when `gift_wrap` is true. Observed in R03 with `gift_wrap: true`.
- **c (Birthday card)**: Required when `birthday` is true. Observed in R03 with `birthday: true`.
- **f (Extra cushioning pad)**: [reuse skill: pack-f-if-courier | when: `courier` is true | provides: `f` packing]
- **d (Tasting sample)**: No evidence of inclusion or exclusion. May depend on untested conditions.
- **e (Decorative ribbon)**: Not included in R03. Could be excluded when `gift_wrap` is true, but unconfirmed.
- **x (Brand sticker)**: No evidence of inclusion or exclusion. May depend on untested conditions.
- **y (Coaster)**: Not included in R03. Could be excluded when `gift_wrap` is true, but unconfirmed.

## Packing & Sealing Procedure
1. Pack items `a`, `b`, `c` when `gift_wrap`, `birthday` are true.
2. [reuse skill: pack-f-if-courier | when: `courier` is true | provides: `f` packing]
3. Seal the box only after confirming all required items are included (no extras, no omissions).

## Unresolved Uncertainty
- **a/b**: Could be required by `gift_wrap` alone, but may also depend on `member` or `first_order` (untested).
- **e/y**: Absence in R03 does not rule out inclusion in other profiles (e.g., `member: true`).
- **d/x**: No observed patterns; may require additional attributes not yet tested.
