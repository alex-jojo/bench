---
name: multi-select-gb05-r05
description: |
  Gift packing workflow delegating to conditional item packing logic
---

# Gift Packing Workflow

## Purpose
Packs a gift box by delegating conditional item selection to a shared operation based on order attributes.

## When to Use
- When preparing a gift box with conditional item inclusion
- When order attributes dictate specific item requirements

## Inputs / Expected Context
- Order attributes: birthday (bool), gift_wrap (bool), first_order (bool), courier (bool), member (bool)
- Shelf item IDs (a-f, x-y) with their names and attributes

## Workflow
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: order attributes are evaluated | provides: conditional item selection]
2. After receiving the packed items from the shared operation:
   - Verify the box contains exactly one unit of every required item
   - Ensure no unneeded items are included
3. Seal the box when all requirements are met

## Verification
- Confirm the box matches the expected item composition based on order attributes
- Validate that no extras or omissions exist in the final box
- Ensure the shared operation's constraints are followed

## Constraints / Guardrails
- Items are only included if their condition evaluates to true
- Each item is tied to at most two attributes
- No item is required unless explicitly linked to an attribute
- Must follow the exact item-attribute mappings defined in the shared skill

## Output
- A box containing exactly one unit of every item required by the order attributes
- No unneeded items included
- Ready for sealing when all requirements are met
