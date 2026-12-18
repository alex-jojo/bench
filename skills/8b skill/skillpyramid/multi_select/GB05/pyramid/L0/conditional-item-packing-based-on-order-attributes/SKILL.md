---
name: conditional-item-packing-based-on-order-attributes
description: |
  Core operation for conditionally packing items based on order attributes
---

# Conditional Item Packing Based on Order Attributes

## Purpose
Determines which items to pack based on order attributes like birthday, gift_wrap, first_order, courier, and member.

## When to Use
- When packing a gift box and evaluating item inclusion based on order attributes
- Before sealing the box to ensure exact item requirements

## Inputs / Expected Context
- Order attributes: birthday (bool), gift_wrap (bool), first_order (bool), courier (bool), member (bool)
- Shelf item IDs (a-f, x-y) with their names and attributes

## Workflow
1. Evaluate each order attribute (birthday, gift_wrap, first_order, courier, member)
2. For each attribute, check if it is true:
   - If true, pack items explicitly tied to this attribute
   - If false, exclude items that depend on this attribute
3. For items tied to multiple attributes, apply the condition that evaluates to true
4. Ensure no items are packed unless their inclusion condition is explicitly met
5. Seal only when the box contains exactly one unit of every required item and no others

## Verification
- Confirm all packed items match the order attributes' truth values
- Ensure no extras or omissions in the final box
- Validate that items tied to multiple attributes are included based on their conditions

## Constraints / Guardrails
- Each item is tied to at most two attributes
- Items are only included if their inclusion condition is explicitly met
- No item is required unless explicitly linked to an attribute
- Must follow the exact item-attribute mappings defined in the specific skill

## Output
- A box containing exactly one unit of every item required by the order attributes
- No unneeded items included
- Ready for sealing when all requirements are met
