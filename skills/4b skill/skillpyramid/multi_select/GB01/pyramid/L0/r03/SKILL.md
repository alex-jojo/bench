---
name: multi-select-gb01-r03
description: |
  Gift Packing Skill for Profile-02
---

```markdown
# Gift Packing Skill for Profile-02

## Applicability
- **a (Tea)**: Required when `member` is true.
- **b (Cookies)**: Required when `member` is true.
- **c (Birthday card)**: Never required (birthday is false).
- **d (Tasting sample)**: Never required (no attribute links).
- **e (Decorative ribbon)**: Never required (gift_wrap is false, no reward for first pack).
- **f (Extra cushioning pad)**: Never required (no attribute links, first pack not rewarded).
- **x (Brand sticker)**: Never required (no attribute links, first pack not rewarded).
- **y (Coaster)**: Never required (no attribute links, first pack not rewarded).

## Packing and Sealing Procedure
1. **Pack** `a` and `b` if `member` is true.
2. **Seal** the box only after confirming exactly one unit of `a` and `b` are present, with no other items.

## Unresolved Uncertainty
- **e (Decorative ribbon)**: No attribute explicitly links it to the order profile. Its inclusion in the failed attempt (R03) suggests it may be required under untested conditions (e.g., courier delivery, but courier is false here).
- **f (Extra cushioning pad)**: No attribute links it to the order profile. Its inclusion in R03 may be due to untested policy rules (e.g., first_order status, but first_order is false here).

## Cited Evidence
- **R03**: Sealed box included `a, f, y, b, x, e` (task_success: false). `a` and `b` were rewarded, while others were not. This confirms `a` and `b` are required, and others are not.
- **Policy**: Items are required based on at most two attributes. `a` and `b` align with `member` being true, while others lack explicit attribute links.
```
