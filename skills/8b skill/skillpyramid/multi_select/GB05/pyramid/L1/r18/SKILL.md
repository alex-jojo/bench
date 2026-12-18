---
name: multi-select-gb05-r18
description: |
  Skill for packing gift wrap orders using conditional item selection based on order attributes
---

# Gift Box Packing for Gift Wrap Orders  
## Purpose  
Handles gift box packing when `gift_wrap` is true by leveraging conditional item selection based on order attributes  

## When to Use  
- **Trigger**: When `gift_wrap` is true  
- **Required**: Access to order attributes (birthday, first_order, courier, member) and shelf item mappings  

## Inputs / Expected Context  
- Order attributes: birthday (bool), gift_wrap (bool), first_order (bool), courier (bool), member (bool)  
- Shelf item IDs (a-f, x-y) with their names and attribute dependencies  

## Workflow  
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: gift_wrap is true | provides: attribute-driven item inclusion]  
2. Verify the box contains exactly one unit of every item required by `gift_wrap` = true  
3. Ensure no additional items are included beyond those specified by the condition  
4. Seal the box only when all requirements are fully met  

## Verification  
- Confirm items packed match `gift_wrap` = true conditions  
- Validate no unneeded items are included  
- Ensure sealing occurs only when requirements are precisely met  

## Constraints / Guardrails  
- Relies on `conditional-item-packing-based-on-order-attributes` for item-attribute mappings  
- No direct item specification; depends entirely on shared logic  
- Must follow exact mappings defined in the shared skill  

## Output  
- A box containing exactly one unit of every item required by `gift_wrap` = true  
- No unneeded items included  
- Ready for sealing when all requirements are met
