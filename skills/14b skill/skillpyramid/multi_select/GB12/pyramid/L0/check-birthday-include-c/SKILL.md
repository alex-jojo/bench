---
name: check-birthday-include-c
description: |
  Check if birthday is true and include item c (Birthday card) in the box
---

# Check Birthday and Include Card  

## Purpose  
Verify the `birthday` attribute and conditionally add item `c` (Birthday card) to the gift box when `birthday` is true.  

## When to Use  
When the order slip explicitly marks "Birthday occasion" as **Yes** (`birthday: true`).  

## Inputs / Expected Context  
- Order slip with the `birthday` attribute set to true or false.  
- Access to the shelf item `c` (Birthday card).  

## Workflow  
[reuse skill: check-birthday-include-c | when: birthday: true | provides: conditional inclusion of item c]  
1. Check the `birthday` attribute from the order slip.  
2. If `birthday` is **true**, call `pack("c")` to add one unit of the Birthday card to the box.  
3. If `birthday` is **false**, take no action for this item.  

## Verification  
- Confirm that item `c` is present in the box **only when** `birthday` is true.  
- Ensure no extra steps or items are added for this condition.  

## Constraints / Guardrails  
- This skill applies **only** to the `birthday` attribute and item `c`.  
- Does not handle other items or attributes (e.g., `gift_wrap`, `courier`).  
- Must not be used in isolation to determine full packing rules.  

## Output  
- A single unit of item `c` (Birthday card) in the box if `birthday: true`.  
- No changes to the box if `birthday: false`.
