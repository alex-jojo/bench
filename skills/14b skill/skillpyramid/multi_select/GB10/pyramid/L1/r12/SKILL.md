---
name: multi-select-gb10-r12
description: |
  Provisional Skill for Gift Box Packing with Conditional Inclusion
---

# Provisional Skill for Gift Box Packing (Revised)

## Purpose
Pack a gift box according to observed order attributes using a reusable conditional inclusion policy.

## When to Use
When processing an order with `courier: true` and all other attributes (`birthday`, `gift_wrap`, `first_order`) set to false.

## Inputs / Expected Context
- Order attributes: `courier: true`, `birthday: false`, `gift_wrap: false`, `first_order: false`
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: item inclusion list]
2. Pack one unit of each item identified by the conditional-item-inclusion skill.
3. Seal the box immediately after packing.

## Verification
- Confirm the box contains exactly one unit of item `f` (Extra cushioning pad) based on `courier: true`.
- Ensure no other items are present, as no other attributes are active.

## Constraints / Guardrails
- Do not assume inclusion of items `a` or `b` unless `first_order: true` is also active.
- Do not include items `c`, `d`, `e`, `x`, or `y` unless explicitly required by active attributes.

## Output
A sealed gift box containing only item `f` (Extra cushioning pad), as determined by the conditional-item-inclusion policy.
