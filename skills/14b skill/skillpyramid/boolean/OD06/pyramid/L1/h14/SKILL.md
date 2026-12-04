---
name: OD-od06-h14
description: |
  Use shared promotion evaluation to confirm store-brand item triggers free shipping via third condition
---

# Evaluate Store-Brand Item Promotion via Shared Condition Framework

## Purpose  
Confirm that an order with a store-brand item (fact e) triggers "Free shipping" via the third condition using the shared promotion evaluation framework

## When to Use  
- When verifying that fact e (store-brand item) activates a promotion in the third condition  
- When the third condition is defined as "e OR f" and fact e is true  

## Inputs / Expected Context  
- Boolean flags for facts a-f  
- Three ordered conditions:  
  1. `c AND e` (app + store-brand)  
  2. `b AND d AND e` (member + subtotal + store-brand)  
  3. `e OR f` (store-brand item or weekend order)  
- Default promotion label "No promotion"  

## Workflow  
1. [reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: checking promotion conditions | provides: promotion label]  
   - Pass the three ordered conditions and default to the shared skill  
   - The shared skill will check conditions in order and return the first applicable promotion  

## Verification  
Confirm that the shared skill returns "Free shipping" when the third condition (`e OR f`) is true due to fact e being true  

## Constraints / Guardrails  
- Assumes the third condition is `e OR f` and fact e is true in this context  
- Requires the shared skill to be available for reuse  

## Output  
The promotion label "Free shipping" if the third condition is true, otherwise the default "No promotion"
