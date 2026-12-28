---
name: multi-select-gb03-r14
description: |
  When to use multi-select-gb03-r14.
---

# Gift Box Packing for Order Attributes

## Purpose
A reusable capability to pack items based on order attributes like first_order, gift_wrap, and birthday.

## When to Use
- When the order has `first_order: true`, `gift_wrap: true`, or `birthday: true`.

## Inputs / Expected Context
- `first_order`: Boolean value indicating if the order is a first purchase.
- `gift_wrap`: Boolean value indicating if gift wrapping is requested.
- `birthday`: Boolean value indicating if the order is for a birthday.
- `member`: Boolean value (optional, but relevant for other conditions).

## Workflow
1. **Pack** items `a`, `b`, and `d` if `first_order` is true.
2. **Pack** item `e` if `gift_wrap` is true.
3. [reuse skill: pack-birthday-card-on-birthday when: birthday is true provides: pack c]
4. **Seal** the box only after confirming the box contains exactly one unit of each required item and no others.

## Verification
- Confirm the box contains exactly one unit of `a`, `b`, `d`, `e`, and `c` (if applicable) when conditions are met.
- Ensure no extra items are included beyond the required ones.

## Constraints / Guardrails
- Only applies when `first_order`, `gift_wrap`, or `birthday` conditions are true.
- Does not interfere with other packing rules (e.g., member status, courier delivery).
- Assumes no conflicting conditions override this rule.

## Output
A box containing exactly one unit of each required item (`a`, `b`, `d`, `e`, and `c` if `birthday` is true) and no other items.
