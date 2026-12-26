---
name: multi-select-gb06-r01
description: |
  Gift Packing Skill for Profile-20
---

```markdown
# Gift Packing Skill for Profile-20

## Applicability
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `courier` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Untested; no evidence in this profile.
- **x (Brand sticker)**: Untested; no evidence in this profile.
- **y (Coaster)**: Untested; no evidence in this profile.

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:
   - If `first_order` is true, pack **a** and **b**.
   - If `courier` is true, pack **d**.
   - If `birthday` is true, pack **c**.
   - If `gift_wrap` is true, pack **e**.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Unresolved Uncertainties
- **d (Tasting sample)**: May also depend on `first_order` or `gift_wrap`, but this profile only confirms `courier` as a trigger.
- **f, x, y**: No evidence in this profile to determine their inclusion conditions.
- **e (Decorative ribbon)**: May be required for `gift_wrap` or `courier`, but this profile only confirms `gift_wrap` is false.

## Evidence Cited
- **R01**: Successful sealing with items **a**, **b**, and **d** when `first_order` is true, `courier` is true, and `gift_wrap` is false. This supports the inclusion of **a**, **b**, and **d** under their respective conditions.
```
