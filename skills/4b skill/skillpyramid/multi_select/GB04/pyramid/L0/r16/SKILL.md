---
name: multi-select-gb04-r16
description: |
  Provisional Skill: Gift Packing for Profile-23
---

```markdown
# Provisional Skill: Gift Packing for Profile-23

## Applicability
- **a (Tea)**: Required if `first_order` is true.
- **b (Cookies)**: Required if `member` is true.
- **d (Tasting sample)**: Required if `courier` is true.
- **c (Birthday card)**: Not included in this profile. Unresolved: May require `birthday` and `gift_wrap` both true.
- **e (Decorative ribbon)**: Not included. Unresolved: May require `birthday` or `gift_wrap`.
- **f (Extra cushioning pad)**: Not included. Unresolved: May require `gift_wrap` or `courier`.
- **x (Brand sticker)**: Not included. Unresolved: May require `member` or `first_order`.
- **y (Coaster)**: Not included. Unresolved: May require `courier` or `gift_wrap`.

## Packing & Sealing Procedure
1. **Pack** items based on profile attributes:
   - `first_order` → pack `a` (Tea).
   - `member` → pack `b` (Cookies).
   - `courier` → pack `d` (Tasting sample).
2. **Seal** when box contains exactly one unit of each required item and no others.

## Unresolved Uncertainties
- **c (Birthday card)**: Not included despite `birthday` being true. Could require `gift_wrap` to be true (not the case here).
- **e (Decorative ribbon)**: May be required for `birthday` or `gift_wrap`, but no evidence in this profile.
- **f (Extra cushioning pad)**: May be required for `gift_wrap` or `courier`, but no evidence in this profile.
- **x (Brand sticker)**: May be required for `member` or `first_order`, but no evidence in this profile.
- **y (Coaster)**: May be required for `courier` or `gift_wrap`, but no evidence in this profile.

## Cited Evidence
- **R16**: Successful sealing with `a`, `b`, `d` when `first_order`, `member`, and `courier` are true. `birthday` and `gift_wrap` are false. No `c`, `e`, `f`, `x`, `y` in box.
```
