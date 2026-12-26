---
name: conditional-item-inclusion-based-on-order-attributes
description: |
  Abstract pattern for conditional gift-box packing based on order attributes
---

# Conditional Item Inclusion Based on Order Attributes  

## Purpose  
Define a generalized framework for determining which items to include in a gift box based on order attributes like `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`.  

## When to Use  
When evaluating order-specific rules for item inclusion, exclusion, or conditional requirements tied to attributes such as customer membership, delivery type, or occasion.  

## Inputs / Expected Context  
- Order slip with attributes: `birthday`, `member`, `first_order`, `gift_wrap`, `courier`  
- Shelf inventory of items (e.g., `a` to `y`)  
- Task constraints: exactly one unit of each required item, no unneeded items  

## Workflow  
1. **Evaluate Order Attributes**: Check the values of `birthday`, `member`, `first_order`, `gift_wrap`, and `courier` from the order slip.  
2. **Apply Conditional Rules**: For each item, determine inclusion/exclusion based on attribute-specific rules (e.g., `courier: true` → include `f` [cushioning], `birthday: true` → include `c` [birthday card]).  
3. **Pack Items**: Use `pack(item)` to add required items one unit at a time.  
4. **Avoid Unneeded Items**: Exclude items that are not conditionally required (e.g., `x` [brand sticker] when `gift_wrap: false`).  
5. **Seal Box**: Call `seal()` only when all required items are included and no unneeded items are present.  

## Verification  
- Confirm that all required items (per attribute rules) are in the box.  
- Ensure no unneeded items are included (e.g., `x` when `gift_wrap: false`).  
- Validate that the sealed box meets the task success criteria (e.g., `task_success: true`).  

## Constraints / Guardrails  
- Do not assume item requirements based on item names alone (e.g., `birthday` does not automatically require `c` without explicit rules).  
- Avoid including items not explicitly required by the observed conditions.  
- Seal only when all required items are present and no unneeded items are added.  

## Output  
A sealed gift box containing exactly one unit of every item required by the order’s attributes, with no unneeded items.
