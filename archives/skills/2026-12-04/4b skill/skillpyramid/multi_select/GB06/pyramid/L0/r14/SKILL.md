---
name: multi-select-gb06-r14
description: |
  Gift Packing Skill for Profile-22
---

```markdown
# Gift Packing Skill for Profile-22

## Applicability
- **a (Tea)**: Required when `first_order` is true and `courier` is true.
- **b (Cookies)**: Required when `first_order` is true and `courier` is true.
- **d (Tasting sample)**: Required when `first_order` is true and `courier` is true.
- **c (Birthday card)**: Never required (birthday is false).
- **e (Decorative ribbon)**: Never required (no attribute links).
- **f (Extra cushioning pad)**: Never required (no attribute links).
- **x (Brand sticker)**: Unresolved (no clear attribute links).
- **y (Coaster)**: Unresolved (no clear attribute links).

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `d` if `first_order` is true and `courier` is true.
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **x (Brand sticker)** and **y (Coaster)**: No evidence links these items to any order attributes. Their inclusion may depend on unobserved factors or store-specific policies not captured in the provided data.
- **e (Decorative ribbon)** and **f (Extra cushioning pad)**: Not required in this profile, but their exclusion could be due to untested possibilities (e.g., `gift_wrap` being false, but no evidence confirms this).

## Cited Evidence
- **Trajectory R14**: Successful packing of `a`, `b`, `d` when `first_order` and `courier` are true. Other items not packed. No evidence for `x`, `y`, `e`, or `f` in this profile.
```
