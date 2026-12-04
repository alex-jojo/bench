---
name: multi-select-gb05-r03
description: |
  Provisional Skill for Gift Packing with Conditional Inclusion
---

# Provisional Skill for Gift Packing with Conditional Inclusion

## Purpose
Pack required items a (Tea) and b (Cookies) while delegating conditional inclusion of standard gift items (c, e, f) to a reusable logic.

## When to Use
During gift box packing when order attributes (birthday, gift_wrap, courier) may require standard items c, e, or f in addition to required items a and b.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`
- Shelf items: a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon), f (Extra cushioning pad)

## Workflow
1. Pack **a (Tea)** and **b (Cookies)**, which are required based on reward feedback.
2. [reuse skill: conditional-gift-item-inclusion | when: evaluating order attributes | provides: standard gift item inclusion rules]
   - This step determines inclusion of items c, e, and f based on the order's `birthday`, `gift_wrap`, and `courier` flags.
3. Seal the box only when **a**, **b**, and any conditionally included items (c, e, f) are present, with no other items.

## Verification
- Confirm that **a** and **b** are always present
- Confirm that **c** is present only when `birthday` is true
- Confirm that **e** is present only when `gift_wrap` is true
- Confirm that **f** is present only when `courier` is true

## Constraints / Guardrails
- This skill assumes **a** and **b** are always required
- Requires `conditional-gift-item-inclusion` to handle c, e, f logic
- Must not include items d, x, y unless explicitly required by other rules

## Output
A sealed gift box containing:
- Mandatory items: **a (Tea)** and **b (Cookies)**
- Conditional items: **c (Birthday card)**, **e (Decorative ribbon)**, or **f (Extra cushioning pad)** based on order attributes
