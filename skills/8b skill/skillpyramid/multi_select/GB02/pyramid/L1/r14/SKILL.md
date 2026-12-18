---
name: multi-select-gb02-r14
description: |
  Gift Box Packing Rules with Conditional Item Inclusion and Courier Additions
---

# Gift Box Packing Rules with Conditional Item Inclusion and Courier Additions  

## Purpose
Apply conditional item inclusion rules for gift boxes, leveraging shared logic for standard conditions and adding courier-specific requirements.

## When to Use
- When packing a gift box with known order attributes.
- When the policy requires conditional inclusion of items based on attributes like `gift_wrap`, `birthday`, `first_order`, `member`, and `courier`.

## Inputs / Expected Context
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `birthday` (boolean): Indicates if the order is for a birthday.
- `first_order` (boolean): Indicates if the customer is placing their first order.
- `member` (boolean): Indicates if the customer is a store member.
- `courier` (boolean): Indicates if the order is for courier delivery.

## Workflow
1. [reuse skill: conditional-item-inclusion | when: gift_wrap, birthday, first_order, or member | provides: standard conditional item inclusion]
2. Pack `f` (Extra cushioning pad) **only if** `courier` is true.
3. Seal the box only after confirming all required items are included and no extras are present.

## Verification
- Confirm that the box contains items from `conditional-item-inclusion` plus `f` if `courier` is true.
- Ensure no unneeded items are included (e.g., `x`, `y`, or duplicates of required items).

## Constraints / Guardrails
- Relies on `conditional-item-inclusion` for core conditional logic.
- Explicitly adds `f` for `courier`-dependent packing as a distinct rule.
- Does not include items like `x` or `y` unless explicitly required by other conditions.

## Output
- A sealed box containing items from `conditional-item-inclusion` plus `f` if `courier` is true, with no extraneous items.
