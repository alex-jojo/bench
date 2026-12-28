---
name: multi-select-gb01-r14
description: |
  Gift Packing Skill for Profile-09
---

```markdown
# Gift Packing Skill for Profile-09

## Applicability
- **a (Tea)**: Not required. Untested possibility (e.g., first_order: true) is ruled out by this profile's attributes (first_order: false).
- **b (Cookies)**: Not required. No attribute links to this item.
- **c (Birthday card)**: Required when `birthday` is true (confirmed by R14's sealed box containing `c`).
- **d (Tasting sample)**: Not required. No attribute links to this item.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (confirmed by R14's sealed box containing `e`).
- **f (Extra cushioning pad)**: Not required. No attribute links to this item.
- **x (Brand sticker)**: Not required. No attribute links to this item.
- **y (Coaster)**: Not required. No attribute links to this item.

## Packing and Sealing Procedure
1. **Pack** `c` (Birthday card) if `birthday` is true.
2. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
3. **Seal** the box only after confirming the sealed box contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **a (Tea)**: Untested possibility (e.g., `first_order`: true) is ruled out by this profile's attributes (`first_order`: false). However, the observed packing of `a` in R14 suggests an untested possibility that `a` might be required under other conditions not specified in the profile.
- **y (Coaster)**: No evidence links this item to any attribute, but its absence in R14's sealed box does not rule out future requirements.
```
