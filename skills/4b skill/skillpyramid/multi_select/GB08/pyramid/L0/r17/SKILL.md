---
name: multi-select-gb08-r17
description: |
  Gift Packing Skill for Profile-09
---

```markdown
# Gift Packing Skill for Profile-09

## Applicability
- **a (Tea)**: Required if `birthday` is true.
- **b (Cookies)**: Required if `birthday` is true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **c (Birthday card)**: Uncertain; not included in this case but may depend on additional attributes.
- **d (Tasting sample)**: Never required.
- **f (Extra cushioning pad)**: Never required.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `e` if `birthday` is true and `gift_wrap` is true.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Unresolved Uncertainties
- The inclusion of `c (Birthday card)` is not determined by the current evidence. It may depend on untested attributes (e.g., `first_order` or `member` status) not observed in this profile.
- The policy for `d`, `f`, `x`, and `y` remains unconfirmed, as they were never packed in this scenario.

## Evidence Cited
- **Trajectory R17**: Sealed box contains `e`, `b`, and `a` when `birthday` and `gift_wrap` are true. No other items were packed, ruling out their necessity in this profile.
```
