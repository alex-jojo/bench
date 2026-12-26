---
name: multi-select-gb04-r17
description: |
  Provisional Skill for Gift Box Packing with Birthday Card Inclusion
---

# Provisional Skill for Gift Box Packing with Birthday Card Inclusion

## Purpose
Pack a gift box with conditional items based on order attributes, reusing atomic logic for birthday card inclusion.

## When to Use
This skill is used when packing a gift box for an order with specific conditional requirements, particularly when the `birthday` attribute is true.

## Inputs / Expected Context
- Order attributes: `birthday`, `courier`, `first_order`, `gift_wrap`, `member`
- Shelf inventory containing items `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `f` (Extra cushioning pad)
- No conflicting packing rules for other items

## Workflow
1. Pack `f` (Extra cushioning pad) if `courier` is true.
2. Pack `a` (Tea) if `first_order` is true.
3. Pack `b` (Cookies) if `gift_wrap` is true.
4. Pack `d` (Tasting sample) if `member` is true.
5. [reuse skill: include-birthday-card-when-birthday-true | when: `birthday` is true | provides: pack item `c` (Birthday card)]
6. Seal the box only when all required items are present and no extras.

## Verification
- Confirm that the gift box contains:
  - `f` when `courier` is true
  - `a` when `first_order` is true
  - `b` when `gift_wrap` is true
  - `d` when `member` is true
  - `c` when `birthday` is true (via reuse)
- Confirm that no other items are included

## Constraints / Guardrails
- Only applicable to the specific profile observed in R17
- Rules for `f`, `a`, `b`, and `d` are untested and may not generalize
- Does not handle item exclusion logic or conflicting attribute combinations

## Output
A gift box containing:
- `f` (if `courier` is true)
- `a` (if `first_order` is true)
- `b` (if `gift_wrap` is true)
- `d` (if `member` is true)
- `c` (if `birthday` is true)
