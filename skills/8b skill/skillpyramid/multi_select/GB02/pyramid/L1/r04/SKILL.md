---
name: multi-select-gb02-r04
description: |
  Skill: Gift Box Packing Policy for Profile-14 with conditional item inclusion
---

# Gift Box Packing Policy for Profile-14 with Conditional Item Inclusion

## Purpose
Apply conditional item inclusion rules for Profile-14 gift boxes, leveraging shared logic for core item selection.

## When to Use
- When packing a gift box for Profile-14
- When order attributes like first_order and gift_wrap determine item inclusion

## Inputs / Expected Context
- `first_order` (boolean): Customer's first purchase
- `gift_wrap` (boolean): Gift wrapping requested
- `courier` (boolean): Courier delivery required
- Shelf inventory including: a (Tea), b (Cookies), d (Tasting sample)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: gift_wrap, birthday, first_order, member | provides: conditional item inclusion]
2. If `first_order` is true and `gift_wrap` is true, pack **d** (Tasting sample)
3. Seal the box after adding required items

## Verification
- Confirm box contains exactly: 
  - a (Tea) and b (Cookies) if first_order is true
  - d (Tasting sample) if first_order and gift_wrap are both true
- Ensure no extra items are included

## Constraints / Guardrails
- Only includes items with confirmed conditions
- Does not handle items dependent on untested attributes
- Maintains Profile-14-specific logic for d (Tasting sample)

## Output
- Sealed box with conditional items based on order attributes
