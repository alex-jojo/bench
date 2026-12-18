---
name: multi-select-gb05-r16
description: |
  Gift Box Packing Skill with Conditional Item Logic
---

## Gift Box Packing Skill with Conditional Item Logic

### When to Use
- When packing a gift box and evaluating item inclusion based on order attributes
- Before sealing the box to ensure exact item requirements

### Inputs / Expected Context
- Order attributes: birthday (bool), gift_wrap (bool), first_order (bool), courier (bool), member (bool)
- Shelf item IDs (a-f, x-y) with their names and attributes

### Workflow
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: order attributes are evaluated | provides: conditional item inclusion]
2. Seal only when the box contains exactly the required items (R16 failed due to incomplete or incorrect items).

### Verification
- Confirm all packed items match the order attributes' truth values
- Ensure no extras or omissions in the final box
- Validate that items tied to multiple attributes are included based on their conditions

### Constraints / Guardrails
- Each item is tied to at most two attributes
- Items are only included if their inclusion condition is explicitly met
- No item is required unless explicitly linked to an attribute
- Must follow the exact item-attribute mappings defined in the specific skill

### Output
- A box containing exactly one unit of every item required by the order attributes
- No unneeded items included
- Ready for sealing when all requirements are met
