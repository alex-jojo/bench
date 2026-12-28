---
name: OD-od08-h08
description: |
  Applies "Double points" promotion if the customer is a "Member" (b), leveraging sequential condition evaluation with six distinct facts.
---

# OD-od08-h08

## Purpose  
Applies "Double points" promotion when the customer is a "Member" (b), using a reusable condition-evaluation framework.

## When to Use  
- When promotions depend on membership status (b) being true.  
- When sequential condition evaluation is required with six distinct facts (a, b, c, d, e, f).  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  

## Workflow  
[reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: evaluating conditions in sequence | provides: sequential evaluation of conditions using six facts]  
The reusable skill evaluates conditions in order, ensuring each of the six facts is used exactly once. If the first condition (e.g., b: membership status) is true, "Double points" is applied.  

## Verification  
- Confirm that the Sequential-Condition-Evaluation skill correctly evaluates conditions in order.  
- Validate that "Double points" is applied when b is true.  

## Constraints / Guardrails  
- The reused skill must handle all six facts exactly once.  
- The promotion logic depends on the first true condition in the evaluation order.  

## Output  
The promotion applied based on the first true condition (e.g., "Double points", "CNY 20 off", "Free shipping") or "No promotion" if none of the conditions are met.
