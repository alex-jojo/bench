---
name: multi-select-gb03-r01
description: |
  Gift Packing Skill for Profile-01
---

```markdown
# Gift Packing Skill for Profile-01

## Applicability
- **a (Tea)**: Required when `birthday` is true and `gift_wrap` is false. (Evidence from R01: packed and rewarded)
- **b (Cookies)**: Required when `birthday` is true and `gift_wrap` is false. (Evidence from R01: packed and rewarded)
- **c (Birthday card)**: Required when `birthday` is true. (Evidence from R01: packed and rewarded)
- **d (Tasting sample)**: Not required when `gift_wrap` is false. (Evidence from R01: packed but unrewarded)
- **e (Decorative ribbon)**: Not required when `gift_wrap` is false. (Evidence from R01: packed but unrewarded)
- **f (Extra cushioning pad)**: Not required in this profile. (Not packed in R01)
- **x (Brand sticker)**: Not required in this profile. (Not packed in R01)
- **y (Coaster)**: Not required when `gift_wrap` is false. (Evidence from R01: packed but unrewarded)

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `c` if `birthday` is true.
2. **Do not pack** `d`, `e`, `y`, `f`, or `x` if `gift_wrap` is false.
3. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- The inclusion of `a` and `b` in R01 may depend on unobserved factors (e.g., store policy for non-attribute-based items). No evidence rules out alternative conditions for these items.
- The absence of `f` and `x` in R01 does not confirm they are universally unneeded; they may be required in other profiles.
```
