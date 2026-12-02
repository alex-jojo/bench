---
name: multi-select-gb08-r01
description: |
  Gift Packing Skill for Profile-16
---

# Gift Packing Skill for Profile-16

## Applicability
- **a (Tea)**: Required when `courier` is true.
- **b (Cookies)**: Required when `courier` is true.
- **c (Birthday card)**: Never required (not included in successful box).
- **d (Tasting sample)**: Never required (not included in successful box).
- **e (Decorative ribbon)**: Never required (not included in successful box).
- **f (Extra cushioning pad)**: Required when `courier` is true.
- **x (Brand sticker)**: Never required (not included in successful box).
- **y (Coaster)**: Never required (not included in successful box).

## Packing and Sealing Procedure
1. [reuse skill: pack-courier-items | when: courier is true | provides: packing a, b, f]
2. Seal the box only after confirming it contains exactly one unit of each required item (no extras, no missing items).

## Unresolved Uncertainty
- **Items c, d, e, x, y**: No evidence rules out their inclusion under other conditions (e.g., `birthday` or `gift_wrap` true). However, the single example does not confirm their inclusion in this profile.
- **Items a and b**: Their inclusion may also depend on `gift_wrap` being false (since `gift_wrap` is false in this case), but this is not definitively established by the record.
