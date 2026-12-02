---
name: multi-select-gb09-r08
description: |
  Skill: Gift Packing for First Order with Gift Wrap
---

```markdown
# Skill: Gift Packing for First Order with Gift Wrap

## Applicability
- **b (Cookies)**: Required if `first_order` is true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **a (Tea)**: Required if `first_order` is true.
- **d (Tasting sample)**: Required if `gift_wrap` is true.
- **c (Birthday card)**: Never required (birthday is false).
- **f (Extra cushioning pad)**: Unresolved (not included in successful box).
- **x (Brand sticker)**: Unresolved (not included in successful box).
- **y (Coaster)**: Unresolved (not included in successful box).

## Packing and Sealing Procedure
1. **Pack** items `b`, `e`, `a`, and `d` if `first_order` and `gift_wrap` are true.
2. **Seal** the box only after all required items are packed (no extras).

## Unresolved Uncertainty
- **f**, **x**, and **y** are not included in the successful box, but their inclusion depends on untested attributes (e.g., `member`, `courier`, or combinations of attributes not observed in this case).
- The policy may require additional items for `member` status (true) or `courier` delivery (false), but these are not confirmed by this trajectory.

## Evidence
- **R08**: `first_order` and `gift_wrap` true → packed `b`, `e`, `a`, `d` and sealed. No other items included.
- **Constraints**: `birthday` false (no `c`), `courier` false (no `x` or `y`), `member` true (no direct link to items packed).
```
