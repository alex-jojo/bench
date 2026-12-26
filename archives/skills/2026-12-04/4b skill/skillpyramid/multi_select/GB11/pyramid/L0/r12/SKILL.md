---
name: multi-select-gb11-r12
description: |
  Gift Packing Skill for Profile-21
---

```markdown
# Gift Packing Skill for Profile-21

## Applicability
- **a (Tea)**: Required if `first_order` is true.
- **b (Cookies)**: Required if `first_order` is true.
- **c (Birthday card)**: Required if `gift_wrap` is true.
- **d (Tasting sample)**: Required if `first_order` is true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **x (Brand sticker)**: Required if `gift_wrap` is true.
- **y (Coaster)**: Not required by any attribute.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `d` if `first_order` is true.
2. **Pack** item `f` if `courier` is true.
3. **Pack** items `c`, `e`, and `x` if `gift_wrap` is true.
4. **Seal** the box only when it contains exactly one unit of each required item (no extras, no missing items).

## Unresolved Uncertainty
- **d (Tasting sample)**: While included in the successful box for `first_order` true, its inclusion could also depend on `courier` true (since courier is true in this case). No other trajectory confirms this.
- **y (Coaster)**: No attribute in this profile explains its exclusion. It may be unrelated to the current order attributes.

## Evidence
- **Trajectory R12 (Step 4-7)**: Successful packing of `a`, `b`, `d`, `f` under `first_order` true and `courier` true. `gift_wrap` false excludes `c`, `e`, `x`.
- **Rule Exclusion**: `birthday` true does not require `c` (untested possibility), but `gift_wrap` false rules out `c`, `e`, `x`.
```
