---
name: OD-od03-h14
description: |
  Evaluates promotions for first-order customers with store-brand items using a condition hierarchy.
---

# OD-od03-h14: First Order with Store-Brand Item Promotion

## Purpose  
Applies "Double points" promotion when the customer is a first-order customer (a) and the order includes a store-brand item (e).

## When to Use  
- First-order customers with store-brand items.  
- Scenarios where the promotion is determined by a prioritized condition check.  

## Inputs / Expected Context  
- A predefined condition hierarchy (a, e, f).  
- Facts about the order (a: first order, e: store-brand item, f: weekend).  

## Workflow  
[reuse skill: condition-evaluation-framework | when: a and e | provides: sequential condition check]  
1. Evaluate conditions in the specified order (a, e, f).  
2. Apply the promotion associated with the first true condition.  
3. If condition a is true, apply "Double points".  
4. If no conditions are true, default to "No promotion".  

## Verification  
- Confirm the condition order (a, e, f) matches the intended priority.  
- Validate "Double points" is applied only when a is true.  

## Constraints / Guardrails  
- Conditions must be checked in the order a → e → f.  
- No overlapping rules within the same hierarchy.  
- The default must be explicitly defined as the fallback.  

## Output  
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the first valid condition or default.
