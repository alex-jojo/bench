---
name: multi-select-gb04-r11
description: |
  Gift Box Packing Rules with Courier-Specific Conditional Item Inclusion
---

# Gift Box Packing Rules with Courier-Specific Conditional Item Inclusion

## Purpose
Applies core conditional item inclusion logic for gift boxes, with additional courier-specific rules for item d (Tasting sample) and y (Coaster).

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
1. [reuse skill: conditional-item-inclusion-based-on-attributes | when: order attributes are known | provides: core conditional inclusion]  
2. Pack **d (Tasting sample)** if `courier` is true (overrides default gift_wrap condition)  
3. Pack **y (Coaster)** if `courier` is true  
4. Reserve one call to seal the box after confirming all required items  

## Verification
- Confirm core conditional logic from shared skill is applied
- Verify courier-specific items d and y are included when `courier` is true
- Ensure no unneeded items are added

## Constraints / Guardrails
- Only handles core conditional inclusion logic and courier-specific additions
- Does not manage unique item rules (e.g., e, x)
- Must be combined with higher-level skills for full packing logic

## Output
- List of items to include in the gift box based on order attributes, including courier-specific additions
