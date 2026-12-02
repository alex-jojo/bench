---
name: OD-od03-h10
description: |
  A specific promotion rule for orders with store-brand items, leveraging a shared condition-evaluation framework.
---

# OD-od03-h10: Store-Brand Item Promotion

## Purpose  
Apply "Double points" to orders containing store-brand items by delegating condition evaluation to a shared framework.

## When to Use  
- Orders with store-brand items (e) that meet the first condition in a prioritized hierarchy.  
- Scenarios where condition evaluation follows a fixed order with a default fallback.  

## Inputs / Expected Context  
- A condition-evaluation framework for sequential promotion checks.  
- Facts about the order (a-f) including store-brand item (e) and weekend (f).  

## Workflow  
[reuse skill: condition-evaluation-framework | when: evaluating promotion conditions in priority order | provides: sequential condition checks and first-valid-rule application]  
1. Use the framework to check conditions in the specified order.  
2. Apply "Double points" if the store-brand item (e) condition is first valid.  
3. Default to "No promotion" if no conditions apply.  

## Verification  
- Confirm the framework's condition order prioritizes store-brand items (e) first.  
- Validate the framework correctly skips subsequent conditions after the first valid one.  

## Constraints / Guardrails  
- Framework must check conditions in the exact order defined (e → f → d).  
- No conflicting rules within the same promotion hierarchy.  
- Default "No promotion" is only applied when all conditions are false.  

## Output  
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the framework's evaluation.
