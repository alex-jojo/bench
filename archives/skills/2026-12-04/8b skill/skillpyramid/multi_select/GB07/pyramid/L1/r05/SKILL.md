---
name: multi-select-gb07-r05
description: |
  Gift Packing Skill (Provisional) with Conditional Item Inclusion
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **b (Cookies)**: Always required.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **d (Tasting sample)**: Required if `first_order` is false.
- **a (Tea)**: Required if `courier` is true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **c (Birthday card)**: Required if `birthday` is true.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing Procedure
1. Pack **b** (Cookies) first.
2. [reuse skill: conditional-item-inclusion | item: f | attribute: courier | value: true]
3. [reuse skill: conditional-item-inclusion | item: d | attribute: first_order | value: false]
4. [reuse skill: conditional-item-inclusion | item: a | attribute: courier | value: true]
5. [reuse skill: conditional-item-inclusion | item: e | attribute: gift_wrap | value: true]
6. [reuse skill: conditional-item-inclusion | item: c | attribute: birthday | value: true]
7. Seal only after confirming all required items are included.

## Unresolved Uncertainty
- **c (Birthday card)**: No evidence for `birthday` true. Could be required for all orders.
- **x/y**: No evidence for scenarios requiring brand stickers or coasters. Could be context-dependent.
- **d**: Packed in R05 with `first_order` false, but may also be required for `member` true (untested).

## Cited Evidence
- **R05**: `courier` true, `gift_wrap` false, `first_order` false. Box contained `b`, `f`, `d`, `a` but task failed (unknown correct configuration).
