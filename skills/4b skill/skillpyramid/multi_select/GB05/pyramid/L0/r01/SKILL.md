---
name: multi-select-gb05-r01
description: |
  Gift Packing Skill: Profile-14
---

```markdown
# Gift Packing Skill: Profile-14

## Applicability
- **a (Tea)**: Not required. Untested possibility (evidence rules out in this case).
- **b (Cookies)**: Not required. Untested possibility (evidence rules out in this case).
- **c (Birthday card)**: Not required (birthday is false).
- **d (Tasting sample)**: Not required. Untested possibility (evidence rules out in this case).
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Not required (no attribute links).
- **x (Brand sticker)**: Required when `member` is true.
- **y (Coaster)**: Not required. Untested possibility (evidence rules out in this case).

## Packing and Sealing Procedure
1. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
2. **Pack** `x` (Brand sticker) if `member` is true.
3. **Seal** only after confirming the box contains exactly the required items (no extras).

## Unresolved Uncertainty
- **a (Tea)**: No attribute directly links to its inclusion. Could be required in other profiles but untested here.
- **d (Tasting sample)**: No attribute directly links to its inclusion. Could be required in other profiles but untested here.
- **y (Coaster)**: No attribute directly links to its inclusion. Could be required in other profiles but untested here.

## Evidence
- **R01**: Sealed box contained `a`, `y`, `b`, `e`, `d` (task_success: false). `e` (gift_wrap: true) and `x` (member: true) were missing, leading to failure.
- **R01**: First successful packs of `a`, `b`, `e`, `d` earned rewards, but `y` (coaster) was packed with 0 reward, indicating it was unneeded.
- **R01**: `c` (birthday card) was not packed, consistent with `birthday: false`.

## Policy Notes
- **Always required**: `e` (gift_wrap) and `x` (member).
- **Never required**: `a`, `b`, `c`, `d`, `y` in this profile.
- **Unverified**: `a`, `d`, `y` may be required in other profiles but untested here.
```
