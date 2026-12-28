---
name: multi-select-gb10-r07
description: |
  Gift Packing Skill for Profile-29
---

```markdown
# Gift Packing Skill for Profile-29

## Applicability
- **a (Tea)**: Required when `member` is false (applicable here)
- **b (Cookies)**: Required when `first_order` is true (applicable here)
- **c (Birthday card)**: Required when `birthday` is true (applicable here)
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (applicable here)
- **x (Brand sticker)**: Required when `courier` is true (applicable here)
- **f (Extra cushioning pad)**: Unrequired (not included in correct box)
- **d (Tasting sample)**: Unrequired (not included in correct box)
- **y (Coaster)**: Unrequired (not included in correct box)

## Packing and Sealing Procedure
1. **Pack** `a`, `b`, `c`, `e`, and `x` based on order attributes.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no extras.

## Unresolved Uncertainty
- **f** may be required in other profiles with `courier` true, but not in this case.
- **d** and **y** are untested for inclusion in this profile; their exclusion is not definitively ruled out.

## Evidence
- **R07** (step 6): Sealed box missing `e` (required for `gift_wrap: true`) and included `f` (unrequired).
- **R07** (step 5): First successful pack of `a` (member: false), `b` (first_order: true), `c` (birthday: true), `x` (courier: true), and `f` (untested).
- **R07** (step 3): `x` packed but earned 0 reward, suggesting it may be unrequired in this profile.
```
