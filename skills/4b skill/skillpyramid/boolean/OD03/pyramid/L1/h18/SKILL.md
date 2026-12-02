---
name: od-od03-h18
description: |
  A specific instance evaluating promotion conditions based on order facts, delegating to a shared condition-evaluation framework.
---

# OD-OD03-H18

## Purpose  
A concrete example of condition-based promotion evaluation, leveraging a shared framework for structured condition checking.

## When to Use  
- When assessing promotions for orders with specific factual attributes.  
- When the conditions must be evaluated in a fixed order with a defined fallback.  

## Inputs / Expected Context  
- The six facts (a-f) representing the order's attributes.  
- A predefined sequence of three conditions (each using unique facts) for evaluation.  

## Workflow  
[reuse skill: condition-evaluation-framework | when: a-f facts | provides: condition-based promotion decision]  
The framework evaluates the three conditions in order, applying the first true condition's promotion. If none are true, it defaults to "No promotion".

## Verification  
- Confirm the conditions are checked in the correct priority order.  
- Validate the framework's default is only used when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be checked in the exact order specified.  
- No overlapping or conflicting rules within the same hierarchy.  
- The framework's default must be explicitly defined as the fallback.  

## Output  
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the first valid condition or default.
