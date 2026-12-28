---
name: multi-select-gb10-r08
description: |
  Provisional Skill: Gift Packing for Order Attributes
---

```markdown
# Provisional Skill: Gift Packing for Order Attributes

## Applicability
- **a (Tea)**: Required if `first_order` is true.
- **b (Cookies)**: Required if `first_order` is true.
- **f (Extra cushioning pad)**: Required if `first_order` is true.
- **d (Tasting sample)**: Required if `courier` is true.
- **c (Birthday card)**: Not required (ruled out by `birthday` false).
- **e (Decorative ribbon)**: Not required (untested; may depend on `gift_wrap` or `birthday`).
- **x (Brand sticker)**: Not required (untested; may depend on `member` or `first_order`).
- **y (Coaster)**: Not required (untested; may depend on `gift_wrap` or `courier`).

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `f` if `first_order` is true.
2. **Pack** item `d` if `courier` is true.
3. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainties
- **e (Decorative ribbon)**: Not included in the successful box, but its inclusion may depend on `gift_wrap` or `birthday` (untested).
- **x (Brand sticker)**: Not included, but `member` is true. Could be required under different attribute combinations (untested).
- **y (Coaster)**: Not included, but `gift_wrap` is false. May require specific conditions (untested).

## Evidence
- **R08 (successful)**: Box contains `a`, `b`, `f`, `d` with `first_order` true and `courier` true.  
- **R08 (failed)**: No evidence for other items (e.g., `c`, `e`, `x`, `y`), but their absence aligns with `birthday` false and `gift_wrap` false.
```
