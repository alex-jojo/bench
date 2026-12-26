---
name: od-od06-h16
description: |
  Apply "Free shipping" promotion when order includes store-brand item and weekend placement
---

# Apply Free Shipping for Store-Brand Items on Weekends

## Purpose  
Determine if the "Free shipping" promotion applies based on store-brand item presence and weekend order placement using a reusable condition evaluation framework

## When to Use  
- When evaluating if an order qualifies for "Free shipping" based on facts e (store-brand item) and f (weekend placement)  
- When the promotion logic requires checking conditions in priority order with a fallback to "No promotion"

## Inputs / Expected Context  
- Boolean flags for the six facts (a-f)  
- Reuse reference to [reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: promotion evaluation | provides: condition-based promotion selection]

## Workflow  
1. [reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: promotion evaluation | provides: condition-based promotion selection]  
   - Conditions:  
     Condition 1: (e AND f) → "Free shipping"  
     Condition 2: (b AND d AND e) → "CNY 20 off"  
     Condition 3: (a AND d AND e) → "Double points"  
   - Default: "No promotion" if all conditions fail  

## Verification  
Confirm that "Free shipping" is applied when e and f are true, or "No promotion" is used if all conditions fail  

## Constraints / Guardrails  
- Only applies to orders with store-brand items placed on weekends  
- Assumes other conditions (membership, subtotal, first order) are checked in priority order  
- Does not override promotions from higher-priority conditions  

## Output  
"Free shipping" promotion label if conditions e and f are true, or the first applicable promotion from the ordered conditions framework
