---
name: od-od06-h17
description: |
  Apply free shipping promotion based on first-order and subtotal conditions
---

# Free Shipping for First-Order with Subtotal

## Purpose  
Determine if the "Free shipping" promotion applies by evaluating ordered conditions involving first-order status (a) and merchandise subtotal (d)

## When to Use  
- When checking if a customer's first order (a) with subtotal ≥ CNY 200 (d) qualifies for free shipping  
- When conditions must be checked in priority order with default fallback  

## Inputs / Expected Context  
- Boolean flags for facts a (first order), d (subtotal ≥ 200 CNY), and other facts (b, c, e, f)  
- Three ordered conditions:  
  1. `a AND d` (first-order + subtotal ≥ 200)  
  2. `d AND e` (subtotal ≥ 200 + store-brand item)  
  3. `e AND f` (store-brand item + weekend order)  
- Default promotion: "No promotion"  

## Workflow  
[reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: checking promotion eligibility | provides: first applicable promotion label]  

## Verification  
Confirm that the first true condition matches the applied promotion ("Free shipping" for condition 1, 2, or 3) or that the default was used when all conditions failed  

## Constraints / Guardrails  
- Conditions are evaluated in strict priority order (1 > 2 > 3)  
- Default is only applied when all three conditions explicitly fail  
- Assumes no overlapping conditions that could trigger multiple promotions  

## Output  
"Free shipping" if any of the three conditions are true, otherwise "No promotion"
