---
name: multi-select-gb04-r09
description: |
  Gift Box Packing Rules with Conditional Item Inclusion and First-Order Tasting Sample
---

# Gift Box Packing Rules with Conditional Item Inclusion and First-Order Tasting Sample

## Purpose
Applies conditional item inclusion logic for gift box packing, with a specific rule for first-order customers requiring a tasting sample.

## When to Use
- When packing a gift box with conditional item requirements
- When order attributes (birthday, courier, first_order, member, gift_wrap) are known
- When handling first-order customer-specific rules

## Inputs / Expected Context
- `birthday` (boolean): Indicates if the order is for a birthday
- `courier` (boolean): Indicates if delivery is via courier
- `first_order` (boolean): Indicates if this is the customer's first purchase
- `member` (boolean): Indicates if the customer is a store member
- `gift_wrap` (boolean): Indicates if gift wrapping is requested

## Workflow
1. **Reuse core logic:**  
   [reuse skill: conditional-item-inclusion-based-on-attributes | when: `birthday`, `courier`, `first_order`, `member`, `gift_wrap` | provides: conditional item inclusion for `c`, `f`, `a`, `b`, `e`]  
2. **Check context-specific rules:**  
   - If `first_order` is true, include `d` (Tasting sample)  
3. **Seal the box** only when it contains exactly the required items (confirmed by the policy).  

## Verification
- Confirm items are included exactly when their conditions are met  
- Ensure no unneeded items are added  
- Validate `d` (tasting sample) is included only when `first_order` is true  

## Constraints / Guardrails
- Only handles the core conditional inclusion logic from the shared skill  
- Adds a single context-specific rule for `first_order`  
- Must be combined with the shared skill for full packing logic  

## Output
- List of items to include in the gift box based on order attributes, including a tasting sample for first-order customers
