---
name: multi-select-gb04-r10
description: |
  Gift Packing Skill for Profile-12
---

```markdown
# Gift Packing Skill for Profile-12

## Applicability
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **c (Birthday card)**: Not required when `birthday` is false.
- **d (Tasting sample)**: Not required when `gift_wrap` is true (confirmed in this profile).
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Not required in this profile.
- **x (Brand sticker)**: Not required in this profile.
- **y (Coaster)**: Not required in this profile.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `e` if `first_order` and `gift_wrap` are true.
2. **Seal** the box only after confirming exactly one unit of each required item (no extras).

## Unresolved Uncertainty
- **d (Tasting sample)**: Untested in other profiles. Evidence from this profile rules it out when `gift_wrap` is true, but no definitive rule exists for other scenarios.
- **f, x, y**: No observed conditions in this profile necessitate their inclusion.
```
