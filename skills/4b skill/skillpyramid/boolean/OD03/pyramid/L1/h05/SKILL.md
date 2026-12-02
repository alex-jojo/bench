---
name: OD-od03-h05
description: |
  Determines the promotion for a first-order customer using a condition-evaluation framework.
---

# OD-od03-h05: First Order Promotion Logic

## Purpose  
Applies "Double points" promotion when the customer's first order (a) is true, leveraging a reusable condition-evaluation framework.

## When to Use  
- First-order promotions requiring condition-based evaluation.  
- Scenarios where the condition-evaluation framework is already in use.  

## Inputs / Expected Context  
- The customer's first-order status (a = true).  
- A predefined condition-evaluation framework for promotion logic.  

## Workflow  
1. Check if the customer's first order (a) is true.  
2. [reuse skill: condition-evaluation-framework | when: a is true | provides: promotion based on first valid condition]  
3. The framework evaluates conditions in order and applies the first valid promotion.  

## Verification  
- Confirm the framework correctly identifies "Double points" for a = true.  
- Validate the framework's condition order aligns with promotion priority.  

## Constraints / Guardrails  
- The framework must prioritize condition checks as defined.  
- No conflicting rules within the same hierarchy.  
- The default "No promotion" is only used when all conditions are false.  

## Output  
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the first valid condition or default.
