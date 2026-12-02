---
name: multi-select-gb06-r19
description: |
  Gift Packing Skill for Profile-03
---

```markdown
# Gift Packing Skill for Profile-03

## Applicability
- **a (Tea)**: Required when `member` is true.
- **b (Cookies)**: Required when `birthday` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **e (Decorative ribbon)**: Required when `birthday` is true.
- **d (Tasting sample)**: Never required.
- **f (Extra cushioning pad)**: Never required.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Pack** item `a` if `member` is true.
2. **Pack** items `b`, `c`, and `e` if `birthday` is true.
3. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- The inclusion of `a` (Tea) depends on `member` being true, but this rule is untested in cases where `member` is false. 
- The requirement for `e` (Decorative ribbon) is tied to `birthday`, but no evidence rules out alternative conditions (e.g., `gift_wrap` or `courier`).
- The absence of `d`, `f`, `x`, and `y` in the successful box does not confirm they are universally unneeded; they may be required under other unobserved conditions.
```
