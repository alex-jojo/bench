---
name: promotion-evaluation-framework
description: |
  Abstract framework for evaluating promotions using three ordered conditions derived from six customer/order facts (a-f), with each fact used exactly once across conditions.
---

# Promotion Evaluation Framework

## Purpose  
Define the overarching structure for determining promotions by evaluating three ordered conditions derived from six facts (a-f), ensuring each fact is used exactly once across conditions and applying the first matching promotion or defaulting to "No promotion".

## When to Use  
When implementing or analyzing promotion rule systems that require evaluating three distinct conditions in sequence using specific combinations of the six facts (a-f), with no overlapping fact usage between conditions.

## Inputs / Expected Context  
- Six binary facts:  
  a = First order  
  b = Membership status is "Member"  
  c = Order placed via app  
  d = Subtotal ≥ CNY 200  
  e = Order includes store-brand item  
  f = Order placed on weekend  

## Workflow  
1. **Define three distinct conditions** using non-overlapping combinations of the six facts (a-f), ensuring all six facts are used exactly once across conditions.  
2. **Evaluate conditions in sequence**: Apply the first condition that is true based on the facts.  
3. **Apply the default** "No promotion" if none of the three conditions are true.  

## Verification  
Confirm the promotion label matches the first true condition or the default if all conditions fail.  

## Constraints / Guardrails  
- **Exclusive fact usage**: All six facts must be distributed uniquely across the three conditions (no repetition or omission).  
- **Ordered evaluation**: The sequence of condition evaluation determines the outcome.  
- **No overlapping logic**: Each condition must use a distinct combination of facts.  

## Output  
A structured promotion rule system that can be instantiated into specific promotion evaluation rules (e.g., "Double points", "CNY 20 off", "Free shipping", or "No promotion").
