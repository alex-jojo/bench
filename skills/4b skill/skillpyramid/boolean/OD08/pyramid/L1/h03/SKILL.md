---
name: OD-od08-h03
description: |
  Applies "Free shipping" promotion when subtotal ≥ CNY 200 and order not placed via app, delegating to shared condition-evaluation logic.
---

# OD-od08-h03

## Purpose  
Applies "Free shipping" promotion when subtotal ≥ CNY 200 and order not placed via app, leveraging shared condition-evaluation logic.

## When to Use  
- When promotions depend on subtotal and app usage.  
- When condition evaluation follows a sequential, fact-unique framework.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- Three conditions, each using a unique combination of facts.  

## Workflow  
[reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: (d and not c) | provides: condition-based promotion assignment]  
The skill delegates to the shared condition-evaluation framework, which sequentially checks conditions using all six facts. The first true condition determines the promotion, with "Free shipping" applied when (d is true and c is false).  

## Verification  
- Confirm the shared skill correctly evaluates conditions in order.  
- Validate that (d and not c) triggers "Free shipping" as specified.  
- Ensure all six facts are used exactly once across conditions.  

## Constraints / Guardrails  
- Depends on the shared skill's correct implementation.  
- Assumes the shared skill's conditions include (d and not c) as a valid trigger.  

## Output  
The promotion applied based on the shared condition-evaluation framework, with "Free shipping" when (d is true and c is false), or "No promotion" otherwise.
