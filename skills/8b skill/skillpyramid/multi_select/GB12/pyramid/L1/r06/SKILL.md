---
name: multi-select-gb12-r06
description: |
  Gift-Packing Skill: Conditional Item Inclusion with Courier Handling
---

# Gift-Packing Skill: Conditional Item Inclusion with Courier Handling

## Purpose
Packs a gift box by reusing core attribute-based item inclusion rules and adding courier-specific logic.

## When to Use
- When packing a gift box with `gift_wrap`, `birthday`, `member`, or `first_order` attributes set to true, and `courier` delivery is requested.

## Inputs / Expected Context
- `member` (boolean): Indicates if the customer is a store member.
- `first_order` (boolean): Indicates if this is the customer's first purchase.
- `birthday` (boolean): Indicates if the order is for a birthday occasion.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `courier` (boolean): Indicates if delivery is via courier.

## Workflow
1. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: `gift_wrap`, `birthday`, `member`, or `first_order` is true | provides: core item inclusion rules]  
2. If `courier` is true, include **f (Extra cushioning pad)**.  
3. Seal the box after confirming all required items are included.  

## Verification
- Confirm the box contains items from the shared skill plus **f** when `courier` is true.  
- Ensure no extras or omissions beyond specified rules.  

## Constraints / Guardrails
- Only uses the shared skill for base inclusion logic.  
- Explicitly adds **f** for `courier` delivery.  
- Does not include **e**, **x**, **d**, or **y** unless explicitly required by other conditions.  

## Output
- A list of items required based on the active order attributes, including **f** for courier delivery.
