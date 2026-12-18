---
name: multi-select-gb05-r04
description: |
  Gift Box Packing with Conditional Item Selection (delegated to shared logic)
---

## Purpose
Packs gift items by delegating conditional logic to a shared skill, focusing on task-specific workflow.

## When to Use
- When preparing a gift box with conditional item inclusion
- When order attributes like birthday, gift_wrap, and member status affect item selection

## Inputs / Expected Context
- Order attributes: birthday (bool), gift_wrap (bool), first_order (bool), courier (bool), member (bool)
- Shelf item IDs (a-f, x-y) with their names and attributes

## Workflow
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: order attributes are evaluated | provides: conditional item inclusion logic]
2. Seal when the box contains exactly one unit of every required item and no others

## Verification
- Confirm all packed items match the order attributes' truth values via shared logic
- Ensure no extras or omissions in the final box
- Validate that items tied to multiple attributes are included based on their conditions

## Constraints / Guardrails
- Must follow the exact item-attribute mappings defined in the shared skill
- No item is required unless explicitly linked to an attribute in the shared skill
- Must preserve the specific item-attribute relationships from the original skill through reuse

## Output
- A box containing exactly one unit of every item required by the order attributes
- No unneeded items included
- Ready for sealing when all requirements are met
