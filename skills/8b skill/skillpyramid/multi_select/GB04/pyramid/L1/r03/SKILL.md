---
name: multi-select-gb04-r03
description: |
  Gift Box Packing Rules with Conditional Item Inclusion
---

# Gift Box Packing Rules with Conditional Item Inclusion

## Purpose
Applies conditional item inclusion logic for gift box packing, delegating core conditional rules to a shared skill while handling item exclusions.

## When to Use
- When packing a gift box with conditional item requirements
- When order attributes (birthday, courier, first_order, member, gift_wrap) are known

## Inputs / Expected Context
- `birthday` (boolean): Indicates if the order is for a birthday
- `courier` (boolean): Indicates if delivery is via courier
- `first_order` (boolean): Indicates if this is the customer's first purchase
- `member` (boolean): Indicates if the customer is a store member
- `gift_wrap` (boolean): Indicates if gift wrapping is requested

## Workflow
1. [reuse skill: conditional-item-inclusion-based-on-attributes | when: order attributes are known | provides: core conditional inclusion logic]
2. After applying the shared conditional logic, explicitly exclude `d`, `e`, `f`, and `y` from the box.
3. Seal the box only after confirming it contains exactly the required items based on the shared logic and exclusions.

## Verification
- Confirm items are included exactly when their conditions are met
- Ensure no unneeded items (d, e, f, y) are added

## Constraints / Guardrails
- Delegates core conditional logic to the shared skill
- Explicitly excludes items d, e, f, y regardless of shared skill output
- Must be combined with the shared skill for full packing logic

## Output
- List of items to include in the gift box based on order attributes, excluding d, e, f, and y
