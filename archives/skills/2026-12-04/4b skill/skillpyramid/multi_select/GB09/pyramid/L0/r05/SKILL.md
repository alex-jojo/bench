---
name: multi-select-gb09-r05
description: |
  Gift Packing Skill for Profile-29
---

```markdown
# Gift Packing Skill for Profile-29

## Applicability
- **a (Tea)**: Required when `birthday` is true (rewarded in R05)
- **b (Cookies)**: Required when `birthday` is true (rewarded in R05)
- **c (Birthday card)**: Always required (explicitly packed in R05)
- **d (Tasting sample)**: Never required (not packed in R05)
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (unpacked in R05, leading to task failure)
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true (packed in R05)
- **x (Brand sticker)**: Unrequired (packed in R05 but earned 0 reward)
- **y (Coaster)**: Never required (not packed in R05)

## Packing & Sealing Procedure
1. **Pack** `c` (Birthday card) for all orders with `birthday: true`.
2. **Pack** `a` (Tea) and `b` (Cookies) for `birthday: true` and `first_order: true`.
3. **Pack** `f` (Extra cushioning pad) and `e` (Decorative ribbon) when `gift_wrap: true`.
4. **Do not pack** `x` (Brand sticker) or `y` (Coaster) under any conditions.
5. **Seal** only after confirming the box contains exactly one unit of each required item.

## Unresolved Uncertainty
- **e (Decorative ribbon)**: The episode R05 failed because it was not packed despite `gift_wrap: true`. This suggests `e` may be required when `gift_wrap: true`, but the policy allows for alternative explanations (e.g., `e` is required only when `gift_wrap: true` and `birthday: true`).

## Evidence
- **R05**: Sealed box included `x` (unneeded) and excluded `e` (required), leading to `task_success: false`. This confirms `e` is required when `gift_wrap: true` and `x` is not.
- **R05**: `a`, `b`, `c`, `f` were packed and rewarded, aligning with `birthday: true` and `gift_wrap: true`.
```
