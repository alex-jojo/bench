---
name: multi-select-gb05-r20
description: |
  Gift Box Packing Policy for Profile-20 using conditional item packing framework
---

# Gift Box Packing Policy for Profile-20

## Purpose
Packs items based on order attributes using a shared conditional packing framework for gift boxes.

## When to Use
- When packing a gift box for Profile-20
- When evaluating item inclusion based on order attributes

## Inputs / Expected Context
- Order attributes: birthday (bool), gift_wrap (bool), first_order (bool)
- Shelf item IDs (a-f, x-y) with their names and attributes

## Workflow
[reuse skill: conditional-item-packing-based-on-order-attributes | when: first_order, birthday, gift_wrap | provides: conditional item inclusion]

1. Confirm all required items are included based on attribute evaluations
2. Reserve seal() after verifying exact item requirements

## Verification
- Confirm items a, b, d are packed when first_order is true
- Ensure c is excluded when birthday is false
- Ensure e is excluded when gift_wrap is false
- Validate no extras or omissions in the final box

## Constraints / Guardrails
- Only pack items explicitly tied to the relevant attributes
- Follow the exact item-attribute mappings defined in this skill
- No item is required unless explicitly linked to an attribute

## Output
- A box containing exactly one unit of every item required by the order attributes
- No unneeded items included
- Ready for sealing when all requirements are met
