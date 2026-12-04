---
name: od-od08-h18
description: |
  **Skill:**
---

Determine promotion for an order where membership status (fact **b**) is the first condition, followed by store-brand + subtotal ≥ CNY200 (d+e) and weekend + app order (f+c). Defaults to "CNY 20 off" if no conditions apply.  

# Evaluate Order Promotion for Membership Priority  

## Purpose  
Apply the correct promotion by delegating condition evaluation to shared logic, prioritizing membership status (b), then store-brand + subtotal (d+e), then weekend + app order (f+c).  

## When to Use  
When determining the promotion for an order where membership status (fact **b**) is the primary condition, and other conditions are evaluated in sequence.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)  
- Three ordered conditions:  
  1. b (member)  
  2. (d AND e) (store-brand item + subtotal ≥ CNY200)  
  3. (f AND c) (weekend + app order)  
- Default promotion: "CNY 20 off"  

## Workflow  
1. [reuse skill: evaluate-conditions-and-apply-promotion | when: evaluating ordered conditions | provides: promotion label]  
   - Pass the three conditions (b, d+e, f+c) and the default "CNY 20 off" to the shared evaluation logic.  
   - The shared logic will apply the first true condition or the default if none apply.  

## Verification  
Confirm the promotion matches the output from the shared evaluation logic, which will:  
- Apply "Double points" if d+e is true  
- Apply "Free shipping" if f+c is true  
- Apply "CNY 20 off" if b is true and higher-priority conditions are false  
- Apply "No promotion" if all conditions are false  

## Constraints / Guardrails  
- Facts a, b, c, d, e, f must be mutually exclusive across conditions.  
- Condition order determines priority (b > d+e > f+c).  

## Output  
The applied promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion").
