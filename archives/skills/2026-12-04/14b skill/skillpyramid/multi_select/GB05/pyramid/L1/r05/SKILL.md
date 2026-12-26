---
name: multi-select-gb05-r05
description: |
  Gift Box Packing Policy for Profile-30 with reusable gift item logic
---

# Gift Box Packing Policy for Profile-30

## Purpose
Pack gift boxes for Profile-30 customers using explicit rules for non-standard items and a reusable logic module for standard gift items.

## When to Use
When processing gift box orders for Profile-30 customers with known attribute flags (birthday, first_order, gift_wrap, courier).

## Inputs / Expected Context
- Order attributes: `birthday`, `first_order`, `gift_wrap`, `courier`
- Shelf items: `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), `y` (Coaster)

## Workflow
1. Pack `b` (Cookies) **if** `first_order` is **true** **and** `gift_wrap` is **true**
2. Pack `d` (Tasting sample) **if** `first_order` is **true**
3. [reuse skill: conditional-gift-item-inclusion | when: evaluating standard gift items | provides: inclusion of `c`, `e`, `f` based on `birthday`, `gift_wrap`, `courier`]
4. Avoid packing unneeded items (e.g., `c` when `birthday` is false)
5. Seal the box **only** when all required items are included **exactly once**

## Verification
- Confirm `b` is present only when `first_order` and `gift_wrap` are both true
- Confirm `d` is present only when `first_order` is true
- Confirm `c`, `e`, `f` are included/excluded exactly as dictated by `conditional-gift-item-inclusion`
- Ensure no unneeded items are packed (e.g., `c` when `birthday` is false)

## Constraints / Guardrails
- `a`, `x`, `y` are excluded unless explicitly required by other rules
- Must combine with `conditional-gift-item-inclusion` for full gift item logic
- Task failure occurs if standard gift items are incorrectly included/excluded

## Output
A correctly packed gift box containing:
- `b` (if first_order and gift_wrap are true)
- `d` (if first_order is true)
- `c`, `e`, `f` as determined by `conditional-gift-item-inclusion`
- No unneeded items
