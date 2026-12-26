---
name: multi-select-gb07-r08
description: |
  Provisional Skill for Gift Packing with Conditional Item Reuse
---

# Provisional Skill for Gift Packing with Conditional Item Reuse

## Purpose
Pack items a (Tea), b (Cookies), and y (Coaster) when `first_order` is true, delegating conditional packing of items c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) to the `conditional-item-pack` shared skill.

## When to Use
When `first_order` is true and order attributes `birthday`, `gift_wrap`, or `courier` may be true.

## Inputs / Expected Context
Order slip with attributes: `first_order` (bool), `birthday` (bool), `gift_wrap` (bool), `courier` (bool)

## Workflow
1. Pack **a (Tea)**, **b (Cookies)**, and **y (Coaster)** if `first_order` is true.
2. [reuse skill: conditional-item-pack | when: `birthday`, `gift_wrap`, or `courier` attributes are true | provides: conditional packing of items c, e, or f]
3. Seal the box only when:
   - Exactly one unit of **a**, **b**, and **y** is present (if `first_order` is true)
   - Items **c**, **e**, and **f** are included based on the `conditional-item-pack` logic
   - No other items are present

## Verification
- **a**, **b**, and **y** are present only when `first_order` is true.
- **c**, **e**, and **f** are present only when their respective conditions (`birthday`, `gift_wrap`, `courier`) are true (verified by `conditional-item-pack`).
- No unrequired items are present in the box.

## Constraints / Guardrails
- Do not pack items d (Tasting sample), x (Brand sticker), or extra copies of a, b, y, c, e, f.
- Only one unit of each required item is allowed.
- Ensure `conditional-item-pack` is called only once per order.

## Output
A box containing:
- Exactly one unit of **a**, **b**, and **y** if `first_order` is true.
- Items **c**, **e**, or **f** based on the true values of `birthday`, `gift_wrap`, or `courier` (via `conditional-item-pack`).
- No other items.
