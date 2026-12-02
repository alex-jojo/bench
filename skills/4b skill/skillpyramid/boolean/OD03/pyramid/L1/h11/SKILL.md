---
name: OD-od03-h11
description: |
  Applies "Free shipping" promotion when the order is placed on Saturday or Sunday (fact f), leveraging the condition-evaluation-framework for structured promotion logic.
---

# Free Shipping Promotion for Weekend Orders

## Purpose  
Applies "Free shipping" promotion based on weekend order placement, using a reusable condition evaluation framework.

## When to Use  
- Orders placed on Saturday or Sunday (fact f).  
- Promotion logic requiring structured condition checks.  

## Inputs / Expected Context  
- Fact f: Order placed on Saturday or Sunday.  
- Condition-evaluation-framework for sequential promotion rule checks.  

## Workflow  
[reuse skill: condition-evaluation-framework | when: order placed on Saturday/Sunday (fact f) | provides: promotion rule evaluation]  
The framework checks the first condition (fact f) and applies "Free shipping" if true. If false, it proceeds to subsequent conditions.  

## Verification  
- Confirm fact f is evaluated first in the condition sequence.  
- Validate "Free shipping" is applied only when fact f is true.  

## Constraints / Guardrails  
- Fact f must be checked before other conditions in the framework.  
- No conflicting rules in the condition hierarchy.  
- Default "No promotion" applies only when all conditions fail.  

## Output  
"Free shipping" promotion if fact f is true; otherwise, proceeds to next conditions or defaults to "No promotion".
