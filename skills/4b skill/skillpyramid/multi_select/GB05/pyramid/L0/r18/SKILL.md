---
name: multi-select-gb05-r18
description: |
  Gift Packing Skill: Trajectory R18
---

```markdown
# Gift Packing Skill: Trajectory R18

## Applicability
- **a (Tea)**: Never required (no attribute triggers inclusion).
- **b (Cookies)**: Untested possibility (packed in R18 but no rule confirms necessity).
- **c (Birthday card)**: Never required (birthday is false).
- **d (Tasting sample)**: Never required (no attribute triggers inclusion).
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.
- **x (Brand sticker)**: Required when `courier` is true.
- **y (Coaster)**: Untested possibility (no evidence in R18).

## Packing and Sealing Procedure
1. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
2. **Pack** `f` (Extra cushioning pad) if `gift_wrap` is true.
3. **Pack** `x` (Brand sticker) if `courier` is true.
4. **Seal** the box only after confirming exactly one unit of each required item is present.

## Unresolved Uncertainty
- **b (Cookies)**: Packed in R18 but no attribute definitively triggers its inclusion. May be an untested possibility.
- **y (Coaster)**: No evidence in R18 to confirm or deny its inclusion based on attributes.

## Evidence
- **R18**: Failed due to missing `x` (Brand sticker) when `courier` was true. Correct box should include `e`, `f`, and `x` for `gift_wrap` and `courier` attributes.
```
