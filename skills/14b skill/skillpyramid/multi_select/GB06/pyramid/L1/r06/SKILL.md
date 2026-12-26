---
name: multi-select-gb06-r06
description: |
  Gift Box Packing with Conditional First-Order Reuse
---

# Gift Box Packing with Conditional First-Order Reuse

## Purpose
Pack a gift box with items based on order attributes, conditionally including first-order items via reuse.

## When to Use
When handling orders with `gift_wrap: true` and/or `courier: true`, and potentially `first_order: true`.

## Inputs / Expected Context
- Order slip with attributes: `gift_wrap`, `courier`, `first_order`
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. If `gift_wrap: true`, pack one unit of item e (Decorative ribbon) using pack("e").
2. If `courier: true`, pack one unit of item f (Extra cushioning pad) using pack("f").
3. If `first_order: true`, invoke [reuse skill: conditional-first-order-items | when: first_order: true | provides: inclusion of a, b, d].
4. Do not include items c, x, or y unless explicitly required by other rules (not observed in this case).
5. Seal the box only when all required items are included (no extra items).

## Verification
- Confirm the box contains:
  - `e` if `gift_wrap: true`
  - `f` if `courier: true`
  - Items `a`, `b`, and `d` (via conditional-first-order-items) if `first_order: true`
- Ensure no extraneous items are present.

## Constraints / Guardrails
- Only applicable when `gift_wrap: true` or `courier: true` are explicitly confirmed.
- The conditional-first-order-items skill must be explicitly invoked when `first_order: true` is detected.
- Does not handle exclusion rules for items not specified in the order attributes.

## Output
A gift box containing:
- `e` (if `gift_wrap: true`)
- `f` (if `courier: true`)
- Items `a`, `b`, and `d` (via conditional-first-order-items) when `first_order: true`
