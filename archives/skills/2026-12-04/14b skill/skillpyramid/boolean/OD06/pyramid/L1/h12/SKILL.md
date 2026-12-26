---
name: OD-od06-h12
description: |
  Apply "Free shipping" promotion when merchandise subtotal ≥ CNY 200 and order includes store-brand item
---

# Free Shipping for Subtotal + Store-Brand Item

## Purpose  
Apply "Free shipping" promotion when the merchandise subtotal is ≥ CNY 200 **and** the order includes a store-brand item, using a shared condition evaluation framework

## When to Use  
- When evaluating if "Free shipping" applies based on facts d (subtotal ≥ 200) and e (store-brand item)  
- When the order is not the customer's first order (a is false) and does not involve app placement (c is false)  

## Inputs / Expected Context  
- Boolean flags for facts a-f (especially d and e)  
- Three ordered conditions:  
  1. d AND e → "Free shipping"  
  2. b AND d AND e → "CNY 20 off"  
  3. a AND d AND e → "Double points"  
- Default promotion label: "No promotion"  

## Workflow  
[reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: checking promotion eligibility | provides: promotion label]  
1. Use the shared framework to evaluate the three ordered conditions with priority hierarchy  
2. The first true condition (or default) determines the applied promotion  

## Verification  
Confirm that "Free shipping" is applied when d and e are true, and no higher-priority condition (e.g., b AND d AND e) is also true  

## Constraints / Guardrails  
- Assumes condition priority hierarchy is defined as:  
  1. d AND e (Free shipping)  
  2. b AND d AND e (CNY 20 off)  
  3. a AND d AND e (Double points)  
- Does not apply if a higher-priority condition is true  

## Output  
"Free shipping" promotion label when applicable, or the first true condition's label from the shared evaluation framework
