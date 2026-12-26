---
name: multi-select-gb07-r12
description: |
  Gift Packing Skill for Profile-01
---

```markdown
# Gift Packing Skill for Profile-01

## Applicability
- **a (Tea)**: Required when `first_order` is false.
- **b (Cookies)**: Required when `first_order` is false.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `birthday` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.
- **y (Coaster)**: Required when `gift_wrap` is true.

## Packing and Sealing Procedure
1. **Pack** items based on the above conditions.
2. **Seal** the box only when it contains exactly one unit of every required item and no others.

## Unresolved Uncertainty
- **x (Brand sticker)**: No evidence in the provided trajectory to determine its inclusion condition. It may be required under other untested attribute combinations (e.g., `member` or `courier`), but this remains unresolved.
- **d (Tasting sample)**: While packed in R12 under `birthday` true, its inclusion could also depend on `gift_wrap` true, but this is not confirmed by the provided data.

## Evidence
- **R12**: Failed due to missing `c` (birthday card) and inclusion of `e`, `f`, `y` (gift_wrap false). Correct box should include `c`, `a`, `b`, `d` (birthday true) and exclude `e`, `f`, `y` (gift_wrap false).
- **Rules**: `c` is always required when `birthday` is true; `a`, `b`, `d` are required when `first_order` is false; `e`, `f`, `y` are required when `gift_wrap` is true.
```
