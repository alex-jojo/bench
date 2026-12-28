---
name: multi-select-gb03-r11
description: |
  Gift Box Packing Policy for Profile-29
---

# Gift Box Packing Policy for Profile-29

## Purpose
Packing a gift box based on profile attributes including first_order, gift_wrap, courier, and birthday.

## When to Use
- When the order has `first_order`, `gift_wrap`, `courier`, or `birthday` attributes defined.

## Inputs / Expected Context
- `first_order`: Boolean value indicating if the order is a first purchase.
- `gift_wrap`: Boolean value indicating if gift wrapping is requested.
- `courier`: Boolean value indicating if courier delivery is selected.
- `birthday`: Boolean value indicating if the order is for a birthday.

## Workflow
1. Pack items `a`, `b`, `d`, and `f` based on the profile attributes: `first_order`, `gift_wrap`, and `courier`.
2. [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: pack c]
3. Seal the box once it contains exactly one unit of each required item and no others.

## Verification
- Confirm the box contains exactly one unit of `a`, `b`, `d`, `f`, and `c` (if applicable) when all conditions are met.
- Ensure items `e`, `x`, and `y` are excluded unless explicitly required by other attributes.

## Constraints / Guardrails
- Only applies when `first_order`, `gift_wrap`, or `courier` are true, or `birthday` is true.
- Does not interfere with other packing rules (e.g., member, first_order, gift_wrap).
- Assumes no conflicting conditions override this rule.

## Output
A box containing exactly one unit of `a`, `b`, `d`, `f`, and optionally `c` (if birthday is true), with no other items.
