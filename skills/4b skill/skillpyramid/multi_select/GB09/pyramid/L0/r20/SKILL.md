---
name: multi-select-gb09-r20
description: |
  Gift Packing Skill: Profile-28
---

```markdown
# Gift Packing Skill: Profile-28

## Applicability
- **a (Tea)**: Required if `first_order` is true (always required in this profile).
- **b (Cookies)**: Required if `first_order` is true (always required in this profile).
- **c (Birthday card)**: Never required (birthday is false).
- **d (Tasting sample)**: Never required (no attribute links).
- **e (Decorative ribbon)**: Required if `gift_wrap` is true (always required in this profile).
- **f (Extra cushioning pad)**: Required if `first_order` is true (always required in this profile).
- **x (Brand sticker)**: Required if `courier` is true (always required in this profile).
- **y (Coaster)**: Required if `gift_wrap` is true (always required in this profile).

## Packing and Sealing Procedure
1. **Pack** items based on order attributes:
   - `first_order` true → pack **a**, **b**, **f**.
   - `gift_wrap` true → pack **e**, **y**.
   - `courier` true → pack **x**.
2. **Seal** only after confirming the box contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **d (Tasting sample)**: No attribute links in this profile; may be required in other profiles.
- **x (Brand sticker)**: Could also be required by `gift_wrap` alone, but evidence only confirms `courier` as a trigger here.

## Evidence
- **R20**: Failed due to missing **e** (ribbon) and **x** (sticker) in the sealed box, despite `gift_wrap` and `courier` being true. This confirms **e** and **x** are required in this profile.
- **R20** also shows **a**, **b**, **f**, and **y** are always required when `first_order` and `gift_wrap` are true.
```
