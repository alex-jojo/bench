---
name: multi-select-gb11-r05
description: |
  Gift Packing Skill for Profile-23
---

```markdown
# Gift Packing Skill for Profile-23

## Applicability
- **a (Tea)**: Required if `first_order` is true.
- **b (Cookies)**: Required if `member` is true.
- **c (Birthday card)**: Required if `gift_wrap` is true.
- **d (Tasting sample)**: Required if `courier` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **x (Brand sticker)**: Not required in this case (untested possibility).
- **y (Coaster)**: Not required in this case (untested possibility).

## Packing and Sealing Procedure
1. **Pack** items based on the following conditions:
   - `first_order` → pack `a`.
   - `member` → pack `b`.
   - `courier` → pack `d` and `f`.
   - `gift_wrap` → pack `c`.
2. **Seal** the box only after all required items are packed (exactly one unit of each required item, no extras).

## Unresolved Uncertainty
- **x (Brand sticker)** and **y (Coaster)** may be required under unobserved conditions (e.g., `birthday` or `first_order`).
- **c (Birthday card)** is not included in this case, but its inclusion depends on `gift_wrap` being true. This rule is derived from the evidence but may not hold in all cases.

## Evidence Cited
- **R05**: Successful packing of `a`, `b`, `d`, `f` with `first_order`, `member`, and `courier` true. `gift_wrap` false, so `c` is excluded. This confirms the conditions for `a`, `b`, `d`, `f`, and rules out `c` in this profile.
```
