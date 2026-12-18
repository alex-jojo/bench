---
name: multi-select-gb05-r13
description: |
  Skill: Gift Box Packing for Profile-12 with conditional item packing
---

# Gift Box Packing for Profile-12  
## Purpose
Packs gift items based on order attributes using a reusable conditional logic framework.

## When to Use
- When packing a gift box for Profile-12
- When order attributes determine item inclusion

## Inputs / Expected Context
- Order attributes: birthday (bool), gift_wrap (bool), first_order (bool), courier (bool), member (bool)
- Shelf item IDs (a-f, x-y) with their names and attributes

## Workflow
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: gift_wrap and first_order are true | provides: conditional item inclusion]
2. Confirm items `a` (Tea), `e` (Decorative ribbon), `b` (Cookies), and `d` (Tasting sample) are included based on attribute conditions
3. Verify absence of `c` (Birthday card) when `birthday` is false
4. Ensure no extras or omissions in the final box
5. Seal only when the box contains exactly one unit of every required item and no others

## Verification
- Confirm items match the order attributes' truth values
- Validate no unneeded items are included
- Ensure exact item requirements are met before sealing

## Constraints / Guardrails
- Only items explicitly linked to attributes in this skill are included
- Must follow the exact item-attribute mappings defined in this skill
- No item is required unless explicitly linked to an attribute

## Output
- A box containing exactly one unit of every item required by the order attributes
- No unneeded items included
- Ready for sealing when all requirements are met
