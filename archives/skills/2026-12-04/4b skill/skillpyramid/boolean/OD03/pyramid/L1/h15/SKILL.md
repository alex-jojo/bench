---
name: OD-od03-h15
description: |
  Evaluates "Free shipping" promotion based on store-brand item and subtotal conditions using a shared condition evaluation framework.
---

# OD-od03-h15: Free Shipping Promotion Evaluation

## Purpose  
Applies "Free shipping" promotion when the order includes a store-brand item and meets the subtotal threshold.

## When to Use  
- Determining promotions for orders with store-brand items and sufficient subtotal.  
- Situations requiring sequential condition checks with a fallback to "No promotion".

## Inputs / Expected Context  
- A predefined condition hierarchy (e.g., store-brand item and subtotal).  
- Facts about the order (a-f) representing its attributes.

## Workflow  
[reuse skill: condition-evaluation-framework | when: store-brand item (e) and subtotal (d) | provides: sequential condition checking]  
1. Check if the order includes a store-brand item (e) and has a merchandise subtotal of at least CNY 200 (d).  
2. If both conditions are true, apply "Free shipping".  
3. If this condition fails, proceed to subsequent conditions in the hierarchy.  
4. If no conditions are met, default to "No promotion".

## Verification  
- Confirm the condition order prioritizes store-brand item and subtotal checks.  
- Validate "Free shipping" is applied only when both e and d are true.  

## Constraints / Guardrails  
- Conditions must be checked in the specified order.  
- No overlapping rules within the same hierarchy.  
- The default "No promotion" is only used when all conditions fail.  

## Output  
A promotion label ("Free shipping" if e and d are true, otherwise "No promotion") based on the condition hierarchy.
