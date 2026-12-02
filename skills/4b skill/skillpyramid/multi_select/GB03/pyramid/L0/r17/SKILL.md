---
name: multi-select-gb03-r17
description: |
  Gift Packing Skill for Profile-17
---

```markdown
# Gift Packing Skill for Profile-17

## Applicability
- **a (Tea)**: Required when `birthday` is true (confirmed in R17).
- **b (Cookies)**: Required when `birthday` is true (confirmed in R17).
- **c (Birthday card)**: Required when `birthday` is true (untested in R17; evidence rules out `gift_wrap` or `courier` as sole triggers).
- **d (Tasting sample)**: Required when `birthday` is true (confirmed in R17).
- **e (Decorative ribbon)**: Required when `birthday` is true (confirmed in R17).
- **f (Extra cushioning pad)**: Required when `courier` is true (confirmed in R17).
- **x (Brand sticker)**: Required when `courier` is true (confirmed in R17).
- **y (Coaster)**: Unresolved; no evidence in R17.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d`, `e`, `f`, `x` if `birthday` is true and `courier` is true.
2. **Pack** `c` if `birthday` is true.
3. **Seal** when box contains exactly one unit of each required item (no extras, no missing items).

## Unresolved Uncertainty
- **y (Coaster)**: No evidence in R17 to confirm or rule out inclusion based on order attributes. May require further testing with different profiles.

## Evidence Cited
- **R17**: Sealed box missing `c` (birthday card) despite `birthday` being true, indicating `c` is required. `x` (brand sticker) was included when `courier` was true.
- **Policy**: Items are required based on at most two attributes; `a`, `b`, `d`, `e`, `f` align with `birthday` and `courier` triggers.
```
