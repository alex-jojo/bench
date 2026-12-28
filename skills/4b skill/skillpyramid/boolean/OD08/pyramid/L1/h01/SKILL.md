---
name: OD-od08-h01
description: |
  Determines promotion based on sequential condition evaluation using six distinct facts, delegating to the canonical condition-evaluation skill.
---

# OD-od08-h01

## Purpose  
Applies promotions based on a sequential evaluation of conditions, leveraging a reusable condition-evaluation framework.

## When to Use  
- When promotions depend on evaluating conditions in a specific order.  
- When six distinct facts (a, b, c, d, e, f) must be used exactly once across three conditions.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- Three conditions, each using a unique combination of facts.  

## Workflow  
[reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: (c or e) | provides: promotion assignment]  
The skill delegates to the canonical condition-evaluation framework, which applies the first true condition's promotion. The second condition (c or e) triggers "CNY 20 off" when the first condition (a or b) is false.  

## Verification  
- Confirm the reuse reference correctly delegates to the canonical skill.  
- Validate that (c or e) is evaluated as the second condition.  
- Ensure "CNY 20 off" is applied when (c or e) is true and prior conditions are false.  

## Constraints / Guardrails  
- Delegates to the canonical skill without reimplementing condition logic.  
- Assumes the canonical skill correctly evaluates conditions in order.  

## Output  
The promotion applied based on the first true condition (e.g., "CNY 20 off") or "No promotion" if none apply.
