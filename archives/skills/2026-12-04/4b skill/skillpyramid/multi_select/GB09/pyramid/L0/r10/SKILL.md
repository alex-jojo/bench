---
name: multi-select-gb09-r10
description: |
  Gift Packing Skill for Profile-27
---

```markdown
# Gift Packing Skill for Profile-27

## Applicability
- **a (Tea)**: Included when `gift_wrap` is true.
- **b (Cookies)**: Included when `gift_wrap` is true.
- **c (Birthday card)**: Included when `birthday` is true.
- **d (Tasting sample)**: Included when `gift_wrap` is true.
- **e (Decorative ribbon)**: Included when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Included when `courier` is true.
- **x (Brand sticker)**: Not required in this profile (untested possibility).
- **y (Coaster)**: Not required in this profile (untested possibility).

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:
   - If `birthday` is true, pack `c`.
   - If `courier` is true, pack `f`.
   - If `gift_wrap` is true, pack `a`, `b`, `d`, `e`.
2. **Seal** the box once all required items are packed (no extras, no missing items).

## Unresolved Uncertainty
- **x (Brand sticker)** and **y (Coaster)** may be required in other profiles with different attributes (e.g., `member` or `first_order` true). This trajectory does not confirm their inclusion.
- **a (Tea)** and **b (Cookies)** could also depend on `member` being true (untested in this profile).
```
