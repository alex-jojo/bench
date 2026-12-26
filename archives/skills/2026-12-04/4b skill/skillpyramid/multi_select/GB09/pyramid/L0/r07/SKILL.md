---
name: multi-select-gb09-r07
description: |
  Gift Packing Skill for Profile-12
---

```markdown
# Gift Packing Skill for Profile-12

## Applicability
- **a (Tea)**: Required when `gift_wrap` is true.
- **b (Cookies)**: Required when `gift_wrap` is true.
- **c (Birthday card)**: Required when `gift_wrap` is true.
- **d (Tasting sample)**: Required when `gift_wrap` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.
- **x (Brand sticker)**: Required when `gift_wrap` is true.
- **y (Coaster)**: Required when `gift_wrap` is true.

## Packing and Sealing Procedure
1. **Pack** all items `a`, `b`, `c`, `d`, `e`, `f`, `x`, `y` if `gift_wrap` is true.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- The inclusion of `e` (Decorative ribbon) and `x` (Brand sticker) is not confirmed by the example. The sealed box in the provided episode lacks these items, but the policy may require them based on `gift_wrap` being true. Further evidence is needed to resolve this ambiguity.
- The example's task_success is false, indicating the sealed box may have been incomplete, but the policy is fixed and does not vary per episode.
```
