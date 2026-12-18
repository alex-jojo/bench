---
name: multi-select-gb02-r06
description: |
  Skill for gift box packing with conditional item inclusion and courier-specific rules
---

# Gift Box Packing with Courier Rules

## Purpose
Pack a gift box with items based on order attributes, including conditional item inclusion and courier-specific requirements.

## When to Use
- When packing a gift box for an order with known attributes.
- When the policy requires conditional inclusion of items like brand stickers and cushioning pads.

## Inputs / Expected Context
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `birthday` (boolean): Indicates if the order is for a birthday.
- `first_order` (boolean): Indicates if the customer is placing their first order.
- `member` (boolean): Indicates if the customer is a store member.
- `courier` (boolean): Indicates if the order is for courier delivery.

## Workflow
1. [reuse skill: conditional-item-inclusion | when: gift_wrap, birthday, first_order, or member are true | provides: e, c, a, b]
2. Pack `x` (Brand sticker) if `member` is true.  
3. Pack `f` (Extra cushioning pad) if `courier` is true.  
4. Seal the box only when it contains exactly the required items (no extra or missing units).  

## Verification
- Confirm that the box contains items from the shared conditional logic (`e`, `c`, `a`, `b`) plus `x` (if `member`) and `f` (if `courier`).  
- Ensure no unneeded items are included (e.g., `y`, `d`) unless explicitly required.  

## Constraints / Guardrails
- Only includes `x` and `f` based on their specific conditions.  
- Relies on the shared skill to handle core conditional logic for `a`, `b`, `c`, and `e`.  
- Does not handle items dependent on untested attributes (e.g., `birthday` or `gift_wrap`).  

## Output
- A sealed box containing items from the shared conditional logic plus `x` (if `member`) and `f` (if `courier`).
