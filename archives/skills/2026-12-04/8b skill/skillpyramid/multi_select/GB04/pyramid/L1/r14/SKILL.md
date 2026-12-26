---
name: multi-select-gb04-r14
description: |
  Gift Box Packing Rules Based on Order Attributes with Reused Conditional Logic
---

# Gift Box Packing Rules Based on Order Attributes with Reused Conditional Logic

## Purpose
Applies conditional rules for gift box packing, reusing core logic for item inclusion based on order attributes while handling specialized item rules.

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
1. [reuse skill: conditional-item-inclusion-based-on-attributes | when: `birthday`, `courier`, `first_order`, `member`, `gift_wrap` are known | provides: core conditional inclusion logic]
2. Pack `d` (Tasting sample) if `gift_wrap` is true
3. Pack `y` (Coaster) if `courier` is true
4. Seal the box only after confirming all required items are included and no extras are present

## Verification
- Confirm items are included exactly when their conditions are met
- Ensure no unneeded items are added

## Constraints / Guardrails
- Only handles specialized item rules (d, y)
- Must be combined with core conditional logic for full packing logic
- Does not manage items like `e` (Decorative ribbon) which are handled by higher-level logic

## Output
- List of items to include in the gift box based on order attributes
