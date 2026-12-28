---
name: multi-select-gb10-r13
description: |
  Gift Packing Skill for Profile-15
---

```markdown
# Gift Packing Skill for Profile-15

## Applicability
- **a (Tea)**: Required when `birthday` is true.
- **b (Cookies)**: Required when `birthday` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `gift_wrap` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `c` if `birthday` is true.
2. **Pack** items `d`, `e`, and `f` if `gift_wrap` is true.
3. **Seal** the box once all required items are packed (no extra items).

## Unresolved Uncertainty
- **x (Brand sticker)** and **y (Coaster)** may be required in other profiles with different attributes (e.g., `member` or `courier`), but are not included in this trajectory.
- The inclusion of `a` and `b` could also depend on `first_order` (true in this case), but evidence only confirms their inclusion under `birthday`.

## Cited Evidence
- **R13**: Successful sealing with items `c`, `f`, `a`, `b`, `e`, `d` when `birthday` and `gift_wrap` are true. No evidence of `x` or `y` being required in this profile.
```
