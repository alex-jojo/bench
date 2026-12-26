---
name: structured-promotion-evaluation
description: |
  **Evaluate three ordered conditions using six facts (a-f) to determine promotions, with the first true condition dictating the outcome.**
---

# Structured Promotion Evaluation  

## Purpose  
Determine the applicable promotion (Double points, CNY 20 off, Free shipping, or No promotion) by sequentially evaluating three conditions composed of six facts (a-f) using logical operators (AND/OR).  

## When to Use  
When assessing promotions for an order based on predefined conditions involving customer status, order details, and purchase context.  

## Inputs / Expected Context  
- Six binary facts:  
  a = First order  
  b = Membership status is "Member"  
  c = Order placed via app  
  d = Subtotal ≥ CNY 200  
  e = Order includes store-brand item  
  f = Order placed on weekend  

## Workflow  
1. **Condition 1**: Evaluate a logical combination of facts (e.g., `a AND b`, `d AND e`, `c AND f`). If true, apply the corresponding promotion (e.g., "Double points", "CNY 20 off", "Free shipping").  
2. **Condition 2**: If Condition 1 is false, evaluate a second logical combination (e.g., `d AND e`, `b AND c`, `e AND f`). If true, apply the corresponding promotion.  
3. **Condition 3**: If Conditions 1 and 2 are false, evaluate a third logical combination (e.g., `e AND NOT f`, `d OR e AND f`). If true, apply the corresponding promotion.  
4. **Default**: If all three conditions are false, apply "No promotion".  

## Verification  
- Confirm that the first true condition (in order) matches the applied promotion.  
- Validate that all six facts are used exactly once across the three conditions.  

## Constraints / Guardrails  
- Conditions must use all six facts without overlap.  
- The order of evaluation determines promotion priority (e.g., weekend orders override other rules).  
- Promotions are mutually exclusive; only the first true condition applies.  

## Output  
- One of four promotions: "Double points", "CNY 20 off", "Free shipping", or "No promotion", based on the first true condition.
