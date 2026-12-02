---
name: multi-select-gb07-r09
description: |
  Gift Packing Skill for Profile-22
---

```markdown
# Gift Packing Skill for Profile-22

## Applicability
- **a (Tea)**: Required if `first_order` is true.
- **b (Cookies)**: Required if `first_order` is true.
- **c (Birthday card)**: Never required (birthday is false).
- **d (Tasting sample)**: Untested possibility (evidence rules it out in this profile).
- **e (Decorative ribbon)**: Never required (gift_wrap is false).
- **f (Extra cushioning pad)**: Required if `first_order` is true.
- **x (Brand sticker)**: Required if `member` and `first_order` are both true.
- **y (Coaster)**: Unresolved uncertainty (no evidence in this profile).

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `f`, and `x` if `first_order` is true and `member` is true.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no extras.

## Unresolved Uncertainty
- **y (Coaster)**: No evidence in this profile to determine its inclusion. Could be required based on `courier` or other untested attributes.
- **d (Tasting sample)**: While `courier` is true, this profile rules it out as an untested possibility.

## Cited Evidence
- **Trajectory R09**: Sealed box contained `d`, `b`, `a`, `f` (task_success: false). This indicates `x` was missing, confirming its requirement under `member` and `first_order`. The inclusion of `d` was an untested possibility, as the correct box should have `x` instead.
```
