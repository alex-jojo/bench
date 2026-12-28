---
name: multi-select-gb05-r20
description: |
  Gift Packing Skill for Profile-20
---

```markdown
# Gift Packing Skill for Profile-20

## Applicability
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **d (Tasting sample)**: Required when `first_order` is true.
- **c (Birthday card)**: Not required (birthday is false).
- **e (Decorative ribbon)**: Not required (gift_wrap is false).
- **f (Extra cushioning pad)**: Not required (not included in sealed box).
- **x (Brand sticker)**: Not required (not included in sealed box).
- **y (Coaster)**: Not required (not included in sealed box).

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `d` if `first_order` is true.
2. **Seal** the box after confirming it contains exactly one unit of each required item.

## Unresolved Uncertainty
- **f (Extra cushioning pad)**: May be required for courier delivery (`courier` is true), but evidence from this trajectory does not confirm its inclusion. This remains untested.
- **x (Brand sticker)**: Not included in the sealed box, but its inclusion could depend on membership (`member` is false) or other unobserved attributes.

## Cited Evidence
- **Trajectory R20 (Step 3-5)**: Sealed box contains `a`, `b`, `d` when `first_order` is true. Other items are excluded, consistent with `gift_wrap` being false and `birthday` being false.
```
