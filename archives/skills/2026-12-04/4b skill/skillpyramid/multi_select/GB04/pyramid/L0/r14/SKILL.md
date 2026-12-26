---
name: multi-select-gb04-r14
description: |
  Gift Packing Skill for Profile-13
---

```markdown
# Gift Packing Skill for Profile-13

## Applicability
- **a (Tea)**: Required if `first_order` is true.
- **b (Cookies)**: Required if `first_order` is true.
- **c (Birthday card)**: Required if `birthday` is true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **d (Tasting sample)**: Not required in this profile (unresolved).
- **f (Extra cushioning pad)**: Not required in this profile (unresolved).
- **x (Brand sticker)**: Not required in this profile (unresolved).
- **y (Coaster)**: Not required in this profile (unresolved).

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:
   - Pack `b` (Cookies) and `a` (Tea) if `first_order` is true.
   - Pack `c` (Birthday card) if `birthday` is true.
   - Pack `e` (Decorative ribbon) if `gift_wrap` is true.
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- Items **d**, **f**, **x**, and **y** are not included in the successful box for this profile. Their inclusion depends on untested possibilities (e.g., `member` or `courier` attributes), but no evidence from this trajectory confirms their necessity.

## Cited Evidence
- **Trajectory R14**: Successful box includes `b`, `a`, `e`, and `c` when `birthday`=true, `gift_wrap`=true, and `first_order`=true. This supports the conditions for `a`, `b`, `c`, and `e`. Other items are not packed, leaving their rules unresolved.
```
