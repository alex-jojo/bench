---
name: promotion-rule-evaluation
description: |
  Evaluate three ordered conditions using six customer/order facts to select the first applicable promotion from four options.
---

# Promotion Rule Evaluation  

## Purpose  
Determine the correct promotion ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions derived from six facts (a-f).  

## When to Use  
When a customer/order needs to be evaluated against a promotion rule system that prioritizes conditions in sequence, using specific combinations of the six facts.  

## Inputs / Expected Context  
- Six binary facts:  
  a = First order  
  b = Membership status is "Member"  
  c = Order placed via app  
  d = Subtotal ≥ CNY 200  
  e = Order includes store-brand item  
  f = Order placed on weekend  

## Workflow  
1. Define three ordered conditions, each using a unique combination of the six facts.  
2. Evaluate conditions in sequence: apply the first condition that is true based on the facts.  
3. If none of the three conditions are true, apply the default "No promotion".  

## Verification  
Confirm the promotion label matches the first true condition or the default if all conditions fail.  

## Constraints / Guardrails  
- All six facts must be used across the three conditions.  
- Each condition must use a distinct combination of facts (no overlap).  
- The order of condition evaluation determines the outcome.  

## Output  
One of the four promotions: "Double points", "CNY 20 off", "Free shipping", or "No promotion".
