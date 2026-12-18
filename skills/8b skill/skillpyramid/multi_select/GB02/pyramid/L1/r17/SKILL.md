---
name: multi-select-gb02-r17
description: |
  Gift Packing Policy for Profile-28 with conditional item inclusion
---

# Gift Packing Policy for Profile-28  
## Purpose
Apply conditional item inclusion rules to pack a gift box based on order attributes.

## When to Use
- When packing a gift box for an order with known attributes (gift_wrap, first_order, etc.).
- When the policy requires items to be included based on specific conditions.

## Inputs / Expected Context
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `first_order` (boolean): Indicates if the customer is placing their first order.
- `birthday` (boolean): Indicates if the order is for a birthday.
- `member` (boolean): Indicates if the customer is a store member.
- `courier` (boolean): Indicates if the order is for courier delivery.

## Workflow
1. [reuse skill: conditional-item-inclusion | when: gift_wrap or first_order | provides: conditional item inclusion]
2. Seal the box after adding all required items.

## Verification
- Confirm that the box contains exactly the items specified by the active attributes.
- Ensure no unneeded items are included (e.g., `x`, `y`, `f` unless explicitly required).

## Constraints / Guardrails
- Only includes items with confirmed conditions (e.g., `e` for `gift_wrap`, `a` and `b` for `first_order`).
- Excludes items with unresolved or varying conditions (e.g., `c`, `d`, `x`, `y`).
- Does not handle items dependent on untested attributes (e.g., `courier` for `f`).

## Output
- A sealed box containing exactly the items required by the active order attributes.
