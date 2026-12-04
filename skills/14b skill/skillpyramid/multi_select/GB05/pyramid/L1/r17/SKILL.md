---
name: multi-select-gb05-r17
description: |
  Provisional Skill for Gift Box Packing with Conditional Item Inclusion Delegation
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack a gift box with required items (a, b) and conditionally include standard gift items (c, e, f) based on order attributes.

## When to Use
When processing gift box packing tasks with conditional item inclusion logic.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** first (they are always required).
2. Use [reuse skill: conditional-gift-item-inclusion | when: evaluating order attributes | provides: conditional inclusion of c, e, f] to determine inclusion of **c (Birthday card)**, **e (Decorative ribbon)**, and **f (Extra cushioning pad)**.
3. Avoid packing **d (Tasting sample)** or **x (Brand sticker)** unless further evidence confirms their inclusion rules.
4. Seal the box only when it contains **a**, **b**, and any items determined by the conditional inclusion skill (c, e, f as applicable).

## Verification
- Confirm that **a** and **b** are always present
- Confirm that **c** is present only when `birthday` is true
- Confirm that **e** is present only when `gift_wrap` is true
- Confirm that **f** is present only when `courier` is true

## Constraints / Guardrails
- This skill only handles items a, b, c, e, f
- Does not handle items d, x, or y without explicit rules
- Must be combined with other skills for complete packing logic

## Output
A gift box containing:
- Always: a (Tea), b (Cookies)
- Conditionally: c (Birthday card), e (Decorative ribbon), f (Extra cushioning pad) based on order attributes
