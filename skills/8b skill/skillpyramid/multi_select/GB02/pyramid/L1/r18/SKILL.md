---
name: multi-select-gb02-r18
description: |
  Skill for gift box packing with courier-specific rules and conditional item inclusion
---

# Gift Box Packing Policy (Provisional) with Courier Rules

## Purpose
Packs a gift box according to order attributes, with specific rules for courier delivery and conditional item inclusion.

## When to Use
- When packing a gift box for an order with known attributes.
- When courier delivery is requested, requiring extra cushioning.

## Inputs / Expected Context
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `birthday` (boolean): Indicates if the order is for a birthday.
- `first_order` (boolean): Indicates if the customer is placing their first order.
- `member` (boolean): Indicates if the customer is a store member.
- `courier` (boolean): Indicates if the order is for courier delivery.

## Workflow
1. [reuse skill: conditional-item-inclusion | when: gift_wrap, birthday, first_order, member | provides: conditional item inclusion]
2. Pack `f` (Extra cushioning pad) if `courier` is true.
3. Seal only when the box contains exactly the required items (no extras).

## Verification
- Confirm that the box contains all items from the reused skill and the courier-specific item `f`.
- Ensure no unneeded items are included (e.g., `x`, `y`, `d`, `e` unless explicitly required).

## Constraints / Guardrails
- Only includes items from the shared skill and the courier-specific rule.
- Excludes items with unresolved conditions (e.g., `d`, `e`, `x`, `y`).
- Does not handle items dependent on untested attributes (e.g., `courier` for `f`).

## Output
- A sealed box containing exactly the items required by the active order attributes, including `f` for courier delivery.
