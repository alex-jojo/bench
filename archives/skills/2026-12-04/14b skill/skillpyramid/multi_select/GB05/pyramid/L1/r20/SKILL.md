---
name: multi-select-gb05-r20
description: |
  Provisional Skill for Gift Box Packing (Instance R20) with conditional item inclusion
---

# Provisional Skill for Gift Box Packing (Instance R20)

## Purpose
Pack gift box with items a (Tea), b (Cookies), and d (Tasting sample) based on `first_order` and `courier` attributes, and delegate standard gift item inclusion (c, e, f) to a shared conditional logic.

## When to Use
During gift box packing for order R20 when `first_order: true` and `courier: true`.

## Inputs / Expected Context
- Order attributes: `first_order`, `courier`
- Shelf items: a (Tea), b (Cookies), d (Tasting sample)
- Reuse reference to conditional-gift-item-inclusion for items c, e, f

## Workflow
1. Pack items `a`, `b`, and `d` when the order has `first_order: true` and `courier: true`.
2. [reuse skill: conditional-gift-item-inclusion | when: evaluating order attributes | provides: inclusion of items c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) based on `birthday`, `gift_wrap`, and `courier`]

## Verification
- Confirm that items `a`, `b`, and `d` are present only when `first_order: true` and `courier: true`
- Confirm that items `c`, `e`, and `f` are included only when their respective attributes (`birthday`, `gift_wrap`, `courier`) are true (verified via referenced skill)

## Constraints / Guardrails
- Limited to order R20's observed conditions (`first_order: true`, `courier: true`)
- Does not handle items x (Brand sticker) or y (Coaster)
- Delegates standard gift item inclusion to conditional-gift-item-inclusion skill

## Output
A gift box containing items `a`, `b`, `d` (when applicable) and any standard gift items (`c`, `e`, `f`) conditionally included via the referenced skill
