---
name: multi-select-gb06-r03
description: |
  Gift box packing with decorative ribbon rule delegation
---

# Gift Box Packing (R03)

## Purpose
Packs gift items based on order attributes, delegating ribbon inclusion to a shared rule

## When to Use
- When packing a gift box for an order with `first_order`, `birthday`, or `courier` attributes
- When evaluating item e (Decorative ribbon) inclusion

## Inputs / Expected Context
- `birthday` boolean attribute
- `first_order` boolean attribute
- `courier` boolean attribute
- `member` boolean attribute
- `gift_wrap` boolean attribute

## Workflow
1. **Pack** items based on these rules:
   - `a` (Tea), `b` (Cookies), `d` (Tasting sample) if `first_order` is true
   - `c` (Birthday card) if `birthday` is true
   - `f` (Extra cushioning pad) if `courier` is true
   - `x` (Brand sticker) if `member` is true or `first_order` is true
   - [reuse skill: gift-wrap-decorative-ribbon | when: gift_wrap is true | provides: pack item e]
2. **Seal** only after verifying all required items are included and no unneeded items are present

## Verification
- Confirm `a`, `b`, `d`, `c`, `f`, and `x` are included when their conditions are met
- Ensure item `e` is only included when `gift_wrap` is true
- Validate no extra units of any item are packed

## Constraints / Guardrails
- Follows the shared decorative ribbon rule from gift-wrap-decorative-ribbon
- Maintains distinct logic for other items/attributes
- Does not include unresolved items like `y` (Coaster)

## Output
- Fully packed gift box with required items and no unneeded additions
