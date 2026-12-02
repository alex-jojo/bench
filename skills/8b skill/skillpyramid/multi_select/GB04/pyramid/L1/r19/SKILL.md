---
name: multi-select-gb04-r19
description: |
  Gift Packing Skill for Profile-14 with Conditional Item Inclusion
---

# Gift Packing Skill for Profile-14

## Applicability Rules
- **e (Decorative ribbon)**: Required if `gift_wrap` is true (handled by shared logic)
- **a (Tea)**: Required if `first_order` is true (handled by shared logic)
- **b (Cookies)**: Required if `first_order` is true (handled by shared logic)
- **d (Tasting sample)**: Required if `gift_wrap` is true (handled by shared logic)
- **x (Brand sticker)**: Excluded unless `member` is true (special rule)
- **c (Birthday card)**: Never required when `birthday` is false
- **f (Extra cushioning pad)**: Untested (special rule)

## Packing Procedure
1. [reuse skill: conditional-item-inclusion-based-on-attributes | when: gift_wrap or first_order | provides: core conditional inclusion]
2. For item **x (Brand sticker)**: Include only if `member` is true
3. For item **f (Extra cushioning pad)**: Include only if `courier` is true
4. Seal only after confirming all required items are included and no extras

## Unresolved Uncertainty
- **x (Brand sticker)**: No trajectory confirms its inclusion condition. May depend on `member` attribute
- **f (Extra cushioning pad)**: No evidence in R19; could depend on `courier` or `first_order`

## Key Evidence
- Task failure in R19 due to including `x` (no reward, incorrect final box). Correct items were `e`, `a`, `b`, `d` for `gift_wrap` and `first_order`.
