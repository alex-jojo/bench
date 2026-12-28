---
name: multi-select-gb01-r09
description: |
  Skill: Gift Packing for First Order with Gift Wrap
---

```markdown
# Skill: Gift Packing for First Order with Gift Wrap

## Applicability
- **a (Tea)**: Required when `first_order` is true and `gift_wrap` is true.
- **b (Cookies)**: Required when `first_order` is true and `gift_wrap` is true.
- **c (Birthday card)**: Never required when `birthday` is false.
- **d (Tasting sample)**: Never required in this profile.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Never required in this profile.
- **x (Brand sticker)**: Never required in this profile.
- **y (Coaster)**: Never required in this profile.

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `e` if `first_order` is true and `gift_wrap` is true.
2. **Seal** the box only after confirming it contains exactly one unit of each required item.

## Unresolved Uncertainty
- The inclusion of `e` (decorative ribbon) depends solely on `gift_wrap` being true, but this is not confirmed by other trajectories.
- The exclusion of `c` (birthday card) when `birthday` is false is not universally proven, as no other trajectories with `birthday` false are provided.
- No evidence confirms whether `a` and `b` are always required or conditional on other attributes (e.g., `member` or `courier`).
```
