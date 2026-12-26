---
name: OD-od03-h16
description: |
  Applies "Double points" promotion when a customer has a first order, placed via the app, and includes a store-brand item.
---

# OD-od03-h16: Double Points Promotion

## Purpose  
Applies the "Double points" promotion based on specific order attributes.

## When to Use  
- First orders placed via the app with store-brand items.  
- Scenarios where the "Double points" promotion is applicable.  

## Inputs / Expected Context  
- Order facts: `a` (first order), `c` (app placement), `e` (store-brand item).  
- The condition-evaluation-framework for sequential promotion checks.  

## Workflow  
[reuse skill: condition-evaluation-framework | when: a and c and e | provides: Double points]  
If the framework confirms the first condition (a, c, e) is true, apply "Double points".  

## Verification  
- Confirm the framework evaluates conditions in the correct order.  
- Validate the promotion is applied only when a, c, and e are true.  

## Constraints / Guardrails  
- Depends on the framework's condition order and default behavior.  
- No conflicting rules in the promotion hierarchy.  

## Output  
"Double points" if a, c, and e are true; otherwise, defaults to "No promotion" via the framework.
